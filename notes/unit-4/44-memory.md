# Memory

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/memory/)

## The Problem: The Graph Forgets

A chatbot must remember what was said before.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## The Idea: A Checkpointer and a thread_id

> **Definition.** A **checkpointer** saves the graph's state after every run. A **thread_id** tells it which conversation to load.

> **add_messages is a reducer.** By default, what a node returns replaces the old value of a key. A reducer changes that. `add_messages` adds the new message to the list, so the history grows. We declare it as `messages: Annotated[list, add_messages]`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## Two Lines Add Memory

The graph stays the same. We only change how it is compiled and called.

```text
class ChatState(TypedDict):
    messages:Annotated[list , add_messages]

memory = MemorySaver()
app = builder.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "dhruv_chat_1"}}
```

> **Two lines add memory:** `compile(checkpointer=memory)`, and a `config` with a `thread_id` in every `invoke`. The nodes and edges do not change.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## Run It: Same Thread, New Thread

We call the graph three times: twice in one thread, once in another.

```text
dhruv_chat_1 | I can see 1 message(s). Last one: 'My name is Dhruv'
dhruv_chat_1 | I can see 3 message(s). Last one: 'What is my name?'
other_chat   | I can see 1 message(s). Last one: 'Hello'
```

> **Same thread: the memory grows.** The second run sees 3 messages: the first question, its answer and the new question. **New thread: it starts again at 1.** This run used a tiny stand-in model that only counts the messages it can see. A real model uses the same messages to answer “Dhruv”.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

## Look Inside the Saved State

We can read the saved state at any time.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).

LangGraph docs

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

[Add memory](https://docs.langchain.com/oss/python/langgraph/add-memory)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/memory/).
