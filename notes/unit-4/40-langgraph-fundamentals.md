# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## The Idea: A Restaurant

Think of a small restaurant. One order passes through two people. This is a tiny graph.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 1: The State

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

The order slip has three lines. Watch them fill up, step by step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Creating the State

The state is a class that lists the keys and their types. LangGraph accepts a few kinds of class. They all hold the same keys, so pick one and move on. The list under the tabs says which one to use.

**TypedDict**

```python
from typing import TypedDict

class State(TypedDict):
    topic:str
    summary:str
    score:str
```

*The simplest way: a class that lists the keys and their types. Most LangGraph code uses this one.*

**Pydantic**

```python
from pydantic import BaseModel , field_validator

class State(BaseModel):
    topic:str
    score:int
    summary:str=""

    @field_validator("score")
    @classmethod
    def score_postive(cls ,v):
        if v <0:
            raise ValueError("score must be postive")
        return v
```

*The same keys, but it checks the data. Here, a negative score raises an error.*

**MessagesState**

```python
from langgraph.graph import MessagesState

class State(MessagesState):
    user_name:str
    language:str
```

*A ready-made state for chat. It already has a messages list, so we only add our own keys next to it.*

## Step 2: Write the Nodes

A **node** is one step of the graph. It is a normal Python function. The kitchen is a node, and so is the cashier.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 3: Put the Nodes in a Graph

We make an empty graph, then add each node with a name.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 4: Connect Them with Edges

The nodes are in the graph. Now we draw the arrows between them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 5: Compile and Run

The graph is ready. Now we build it into an app and run it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).
