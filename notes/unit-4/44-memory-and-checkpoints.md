# Memory and Checkpoints

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/memory-and-checkpoints/)

## 1. The Problem: The Graph Forgets

A chatbot must remember what was said before.

> **Where this matters.** A support chat that remembers the order number, or a tutor that remembers what you already learned.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

## 2. How Memory Works: Three Parts

> **Definition.** A **checkpointer** saves the state of the graph. A **thread_id** is the name of one chat, like a chat in the ChatGPT sidebar.

> **One chat or many?** With one chat, `thread_id` is just a fixed name. It matters when an app has many users, or when the user clicks “New chat”. A new `thread_id` is a new, empty chat.

> **One rule, add and never replace.** It keeps the history growing inside a run, and across calls too: the loaded [Q1, A1] plus your new Q2 becomes [Q1, A1, Q2].

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

## 4. Add Memory: Two Lines

The graph stays the same. We only change how it is compiled and called.

```text
"""Checkpointer: saves a copy of the state after every step, so the next run continues from it"""
memory = MemorySaver()

app = builder.compile(checkpointer=memory)
```

> **The nodes and edges do not change.** Only how we compile and call the graph changes.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

## 5. Run It: Same Thread, New Thread

We call the graph three times: twice in one thread, once in another.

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

## 6. Every Step Is a Checkpoint

The graph keeps a history, like Git.

> **Two limits.** Progress is saved **after each step**, not inside a step. And `MemorySaver` keeps checkpoints in RAM: they survive an error while the program keeps running, but not a restart. The next section shows savers that do survive a restart.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

## 7. Savers: RAM or a Real Database

MemorySaver lives in RAM. For a real app, use a saver that writes to a database.

**MemorySaver**

```bash
pip install nothing to install, it is built in
```

```python
from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()
app = builder.compile(checkpointer=memory)
```

*You need: nothing. The checkpoints live in RAM, so they are gone when the program stops.*

**SqliteSaver**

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

*You need: nothing. SQLite creates the checkpoints.db file and its tables for you. After a restart, use the same thread_id and the chat continues.*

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

*You need: a real Postgres database and its URL. Create a free project on neon.tech, click Connect, copy the direct connection string (no -pooler in the host), and save it in .env as DATABASE_URL. Call setup() once and LangGraph creates the tables. The with block opens the connection and closes it for you, so keep your code inside it.*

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

*You need: a MongoDB database and its URL. Create a free cluster on MongoDB Atlas, click Connect, copy the connection string, and save it in .env as MONGODB_URI. No setup() call: LangGraph creates the database (checkpointing_db), the collections and the indexes. Keep your code inside the with block.*

## 8. Look Inside the Saved State

We can read the saved state at any time.

```text
"""get_state: read the saved state of one thread"""
config = {"configurable": {"thread_id": "dhruv_chat_1"}}
saved = app.get_state(config)
print("saved messages:", len(saved.values["messages"]))
```

> **Next:** our college assistant gets these same two lines, so it remembers the chat.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).

LangGraph docs

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

[Add memory](https://docs.langchain.com/oss/python/langgraph/add-memory)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-and-checkpoints/).
