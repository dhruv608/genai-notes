# Memory with Savers

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/memory-with-savers/)

## 1. The Problem: The Graph Forgets

A chatbot must remember what was said before.

> **Where this matters.** A support chat that remembers the order number, or a tutor that remembers what you already learned.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 2. Memory Is Just a List

A chat is a list of messages, so we can keep the list ourselves.

```text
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
```

> **Memory is just a list.** This works for one chat in one program. For many chats, saved data and checkpoints, we let LangGraph do the work.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 3. Let LangGraph Do It

> **Definition.** A **saver** (also called a **checkpointer**) saves the state of the graph. A **thread_id** is the name of one chat, like a chat in the ChatGPT sidebar.

| The job | By hand | LangGraph |
|---|---|---|
| Keep the old messages between calls | the `history` variable | `MemorySaver` |
| Add the new message to the list | `state["messages"] + [reply]` | `Annotated[list, add_messages]` |
| Know which chat it is | one list for each chat | `thread_id` |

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

```text
"""Checkpointer: saves a copy of the state after every step, so the next run continues from it"""
memory = MemorySaver()

app = builder.compile(checkpointer=memory)
```

> **What is `Annotated`?** `Annotated[list, add_messages]` is still a list. The second part is a note for LangGraph: when a node returns new messages, **add** them to the old list, do not replace it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 4. Run It and Read the Saved Chat

We call the graph twice in the same chat.

```text
"""Every chat has its own unique id"""
config = {"configurable": {"thread_id": "dhruv_chat_1"}}

app.invoke({"messages": [("human", "My name is Dhruv")]}, config=config)
res = app.invoke({"messages": [("human", "What is my name?")]}, config=config)
print("AI:", res["messages"][-1].content)
```

```text
saved = app.get_state(config)
print("saved messages:", len(saved.values["messages"]))
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 5. Every Step Is a Checkpoint

The graph keeps a history, like Git.

> **One limit.** Progress is saved **after each step**, not inside a step. If one step is very long, a failure inside it starts that step again.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).

## 6. Real Savers: Swap One Line

Section 3 used MemorySaver, which forgets when the program stops. For a real app, swap it for one of these.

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory-with-savers/).
