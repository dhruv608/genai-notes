# Memory in LangGraph

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/memory-in-langgraph/)

## 1. The Problem: The Graph Forgets

A chatbot must remember what was said before.

> **Where this matters.** A support chat that remembers the order number, or a tutor that remembers what you already learned.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).

## 2. Memory Is Just a List

No saver yet. We keep the memory ourselves.

```text
return {"messages": state["messages"] + [response]}   # the node: old list + the reply

history.append(("human", question))
res = app.invoke({"messages": history})   # send the whole list
history = res["messages"]                 # keep the new list
```

> **Memory is just a list.** The State is the whiteboard for one run, and `history` is our notebook. When the program stops, the notebook is gone too. Next, LangGraph does this work for us.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).

## 3. Let LangGraph Do It

> **Definition.** A **saver** (also called a **checkpointer**) saves the state of the graph. A **thread_id** is the name of one chat, like a chat in the ChatGPT sidebar.

| The job | By hand | LangGraph |
|---|---|---|
| Keep the old messages between calls | the `history` variable | `MemorySaver` |
| Add the new message to the list | `state["messages"] + [reply]` | `Annotated[list, add_messages]` |
| Know which chat it is | one list for each chat | `thread_id` |

```text
class ChatState(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot_node(state):
    ...
    return {"messages": [response]}   # only the reply
```

```text
memory = MemorySaver()
app = builder.compile(checkpointer=memory)
```

> **What is `Annotated`?** It lets you write extra information next to a type. Python ignores it, LangGraph reads it.`list`: `messages` is a list.`add_messages`: extra information, **how to update it**. When a node returns new messages, **add** them to the old list, do not replace it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).

## 4. Run It

We chat in a loop, in the same thread.

```text
config = {"configurable": {"thread_id": "dhruv_chat_1"}}

res = app.invoke({"messages": [("human", question)]}, config=config)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).

## 5. Every Step Is a Checkpoint

The graph keeps a history, like Git.

> **One limit.** Progress is saved **after each step**, not inside a step. If one step is very long, a failure inside it starts that step again.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).

## 6. Real Savers: Swap One Line

For a real app, swap MemorySaver for one of these.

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

*You give: a file name.LangGraph creates: the file checkpoints.db and its tables (checkpoints, writes) the first time it is used.*

**PostgresSaver (a database)**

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

*You give: a database URL. Create a free Postgres database, copy the direct connection string (not a pooled one) and save it in .env as DATABASE_URL.LangGraph creates: the tables checkpoints, checkpoint_blobs, checkpoint_writes and checkpoint_migrations, when you call setup() once. Keep your code inside the with block.*

**MongoDBSaver (a database)**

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

*You give: a database URL. Create a free MongoDB database, copy its connection string and save it in .env as MONGODB_URI.LangGraph creates: the database checkpointing_db with the collections checkpoints and checkpoint_writes, and their indexes, when the saver starts. There is no setup(). Keep your code inside the with block.*

LangGraph docs

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

[Add memory](https://docs.langchain.com/oss/python/langgraph/add-memory)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-in-langgraph/).
