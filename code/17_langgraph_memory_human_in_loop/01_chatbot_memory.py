import os 
from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model
from typing import TypedDict , Annotated
from langgraph.graph import START , END , StateGraph
from langgraph.graph.message import add_messages

from langgraph.checkpoint.memory import MemorySaver

model = init_chat_model("groq:openai/gpt-oss-20b")


class ChatState(TypedDict):
    messages:Annotated[list , add_messages]


def chatbot_node(state:ChatState):
    response = model.invoke(state["messages"])
    return {"messages":[response]}

builder = StateGraph(ChatState)

builder.add_node("bot",chatbot_node)
builder.add_edge(START ,"bot")
builder.add_edge("bot",END)

"""Checkpointer: saves the state after every run, so the next run continues from it"""
memory = MemorySaver()

app = builder.compile(checkpointer=memory)

"""thread_id = one conversation. A new thread_id = a fresh chat with no memory"""
config = {"configurable": {"thread_id": "dhruv_chat_1"}}


res1 = app.invoke({"messages": [("human", "My name is Dhruv")]}, config=config)
print("AI:", res1["messages"][-1].content)

res2 = app.invoke({"messages": [("human", "What is my name?")]}, config=config)
print("AI:", res2["messages"][-1].content)

"""A new thread_id = a fresh chat: the bot does not know the name"""
config2 = {"configurable": {"thread_id": "other_chat"}}
res3 = app.invoke({"messages": [("human", "What is my name?")]}, config=config2)
print("AI:", res3["messages"][-1].content)

"""get_state: read the saved state of one thread"""
saved = app.get_state(config)
print("saved messages:", len(saved.values["messages"]))
