import os
from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model
from typing import TypedDict , Annotated
from langgraph.graph import START , END , StateGraph
from langgraph.graph.message import add_messages

from langgraph.checkpoint.postgres import PostgresSaver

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

"""PostgresSaver: saves the checkpoints in a Postgres database (for example Neon). DATABASE_URL is in your .env"""
DB_URI = os.getenv("DATABASE_URL")

with PostgresSaver.from_conn_string(DB_URI) as memory:
    memory.setup()  # first time only: LangGraph creates the tables
    app = builder.compile(checkpointer=memory)

    """Each pair is (thread_id, question). The same thread_id = the same chat"""
    chats = [
        ("dhruv_chat_1", "My name is Dhruv"),
        ("dhruv_chat_1", "What is my name?"),
        ("other_chat", "What is my name?"),
    ]

    for thread_id, question in chats:
        config = {"configurable": {"thread_id": thread_id}}
        res = app.invoke({"messages": [("human", question)]}, config=config)
        print(thread_id, "| AI:", res["messages"][-1].content)

    """get_state: read the saved state of one thread"""
    config = {"configurable": {"thread_id": "dhruv_chat_1"}}
    saved = app.get_state(config)
    print("saved messages:", len(saved.values["messages"]))
