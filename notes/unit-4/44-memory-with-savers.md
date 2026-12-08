# Memory with Savers

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/memory-with-savers/)

## 1. The Problem: The Graph Forgets

A chatbot must remember what was said before.

> **Where this matters.** A support chat that remembers the order number, or a tutor that remembers what you already learned.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 2. What Is a Saver?

> **Definition.** A **saver** (also called a **checkpointer**) saves the state of the graph. A **thread_id** is the name of one chat, like a chat in the ChatGPT sidebar.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 3. Build It: The Chatbot Graph

First the chatbot, with no memory yet.

```text
class ChatState(TypedDict):
    messages:Annotated[list , add_messages]

def chatbot_node(state:ChatState):
    response = model.invoke(state["messages"])
    return {"messages":[response]}

builder = StateGraph(ChatState)

builder.add_node("bot",chatbot_node)
builder.add_edge(START ,"bot")
builder.add_edge("bot",END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 4. Add Memory and Run It

Two lines add memory. Then we run the chat.

```text
"""Checkpointer: saves a copy of the state after every step, so the next run continues from it"""
memory = MemorySaver()

app = builder.compile(checkpointer=memory)
```

```text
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
```

```text
"""get_state: read the saved state of one thread"""
config = {"configurable": {"thread_id": "dhruv_chat_1"}}
saved = app.get_state(config)
print("saved messages:", len(saved.values["messages"]))
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 5. Every Step Is a Checkpoint

The graph keeps a history, like Git.

> **One limit.** Progress is saved **after each step**, not inside a step. If one step is very long, a failure inside it starts that step again.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 6. Real Savers: Swap One Line

Section 4 used MemorySaver, which forgets when the program stops. For a real app, swap it for one of these.

**SqliteSaver (a file)**

```bash
pip install pip install langgraph-checkpoint-sqlite
```

```python
import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

conn = sqlite3.connect("checkpoints.db", check_same_thread=False)
memory = SqliteSaver(conn)
app = builder.compile(checkpointer=memory)
```

*You need: nothing. SQLite creates checkpoints.db and its tables for you.*

**PostgresSaver (Neon)**

```bash
pip install pip install langgraph-checkpoint-postgres "psycopg[binary,pool]"
```

```python
from langgraph.checkpoint.postgres import PostgresSaver

DB_URI = os.getenv("DATABASE_URL")   # from your .env

with PostgresSaver.from_conn_string(DB_URI) as memory:
    memory.setup()                   # first time only
    app = builder.compile(checkpointer=memory)
    # run your chats here, inside the with block
```

*You need: a Postgres URL. Create a free project on neon.tech, click Connect, copy the direct string (no -pooler), and save it in .env as DATABASE_URL. Call setup() once and LangGraph creates the tables. Keep your code inside the with block.*

**MongoDBSaver (Atlas)**

```bash
pip install pip install langgraph-checkpoint-mongodb
```

```python
from langgraph.checkpoint.mongodb import MongoDBSaver

MONGODB_URI = os.getenv("MONGODB_URI")   # from your .env

with MongoDBSaver.from_conn_string(MONGODB_URI) as memory:
    app = builder.compile(checkpointer=memory)
    # run your chats here, inside the with block
```

*You need: a MongoDB URL. Create a free cluster on MongoDB Atlas, click Connect, copy the string, and save it in .env as MONGODB_URI. LangGraph creates the database and collections. Keep your code inside the with block.*

LangGraph docs

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

[Add memory](https://docs.langchain.com/oss/python/langgraph/add-memory)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).
