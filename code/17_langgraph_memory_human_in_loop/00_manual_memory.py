import os 
from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model
from typing import TypedDict
from langgraph.graph import START , END , StateGraph

model = init_chat_model("groq:openai/gpt-oss-20b")


"""Memory by hand: the State holds a plain list, and we keep the list ourselves"""
class ChatState(TypedDict):
    messages: list                    # a plain list, no Annotated

def chatbot_node(state: ChatState):
    response = model.invoke(state["messages"])
    return {"messages": state["messages"] + [response]}   # we add the reply ourselves

builder = StateGraph(ChatState)
builder.add_node("bot", chatbot_node)
builder.add_edge(START, "bot")
builder.add_edge("bot", END)
app = builder.compile()               # no MemorySaver

history = []                          # everything said so far: our own memory
while True:
    question = input("You: ")
    if question == "exit":
        break
    history.append(("human", question))
    res = app.invoke({"messages": history})
    history = res["messages"]         # the graph hands the list back. We keep it
    print("AI:", history[-1].content)
