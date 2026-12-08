# Memory

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/memory/)

## 1. The Problem: The Graph Forgets

A chatbot must remember what was said before.

> **Where this matters.** A support chat that remembers the order number, or a tutor that remembers what you already learned.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## 2. The Idea: A Checkpointer, a thread_id and a Reducer

> **Definition.** A **checkpointer** saves the state of the graph. A **thread_id** is the name of one chat, like a chat in the ChatGPT sidebar.

> **One chat or many?** With one chat, `thread_id` is just a fixed name. It matters when an app has many users, or when the user clicks “New chat”. A new `thread_id` is a new, empty chat.

> **One rule, add and never replace.** It keeps the history growing inside a run, and across calls too: the loaded [Q1, A1] plus your new Q2 becomes [Q1, A1, Q2].

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## 4. Add Memory: Two Lines

The graph stays the same. We only change how it is compiled and called.

```text
"""Checkpointer: saves the state after every run, so the next run continues from it"""
memory = MemorySaver()

app = builder.compile(checkpointer=memory)

"""thread_id = one conversation. A new thread_id = a fresh chat with no memory"""
config = {"configurable": {"thread_id": "dhruv_chat_1"}}
```

> **The nodes and edges do not change.** Only how we compile and call the graph changes.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## 5. Run It: Same Thread, New Thread

We call the graph three times: twice in one thread, once in another.

```text
res1 = app.invoke({"messages": [("human", "My name is Dhruv")]}, config=config)
print("AI:", res1["messages"][-1].content)

res2 = app.invoke({"messages": [("human", "What is my name?")]}, config=config)
print("AI:", res2["messages"][-1].content)

"""A new thread_id = a fresh chat: the bot does not know the name"""
config2 = {"configurable": {"thread_id": "other_chat"}}
res3 = app.invoke({"messages": [("human", "What is my name?")]}, config=config2)
print("AI:", res3["messages"][-1].content)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## 6. Look Inside the Saved State

We can read the saved state at any time.

```text
"""get_state: read the saved state of one thread"""
saved = app.get_state(config)
print("saved messages:", len(saved.values["messages"]))
```

> **Next:** our college assistant gets these same two lines, so it remembers the chat.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

LangGraph docs

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

[Add memory](https://docs.langchain.com/oss/python/langgraph/add-memory)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).
