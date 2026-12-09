import os 
from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model
from typing import TypedDict
from langgraph.graph import START , END , StateGraph

model = init_chat_model("groq:openai/gpt-oss-20b")


"""Memory by hand: a chat is just a list, so we keep the list ourselves"""
class ChatState(TypedDict):
    messages: list                    # a plain list

def chatbot_node(state: ChatState):
    response = model.invoke(state["messages"])
    return {"messages": state["messages"] + [response]}   # we add the reply ourselves

builder = StateGraph(ChatState)
builder.add_node("bot", chatbot_node)
builder.add_edge(START, "bot")
builder.add_edge("bot", END)
app = builder.compile()               # no MemorySaver

history = []                          # our own memory
for question in ["My name is Dhruv", "What is my name?"]:
    history.append(("human", question))
    res = app.invoke({"messages": history})
    history = res["messages"]         # keep the new list for the next call
    print("AI:", history[-1].content)
