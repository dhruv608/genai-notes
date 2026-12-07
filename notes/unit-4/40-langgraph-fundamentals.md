# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## The Idea: A Restaurant

Think of a small restaurant. One order passes through two people. This is a tiny graph.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 1: The State

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

The order slip has three keys. Here they are as a class. Watch them fill up, step by step.

```text
class State(TypedDict):
    dish: str
    status: str
    bill: int
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Other Ways to Write the State

The state is a class that lists the keys. LangGraph accepts a few kinds of class. They all hold the same keys, so pick one and move on. The list under the tabs says which one to use.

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

```text
prices = {"pizza": 250, "burger": 150}

def kitchen(state: State):
    return {"status": state["dish"] + " is ready"}

def cashier(state: State):
    return {"bill": prices[state["dish"]]}
```

> **By default, what a node returns replaces the old value of that key.** This is fine for a single value. When a key must collect many values, we use a reducer. We learn it with parallel steps.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 3: Add the Nodes to the Graph

We make an empty graph and add each node with a name.

```text
graph = StateGraph(State)

graph.add_node("kitchen", kitchen)
graph.add_node("cashier", cashier)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 4: Connect Them with Edges

> **Definition.** An **edge** is an arrow from one node to the next. **START** and **END** are two special names: the graph begins at START and stops at END.

```text
graph.add_edge(START, "kitchen")
graph.add_edge("kitchen", "cashier")
graph.add_edge("cashier", END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 5: Compile and Run

The blueprint cannot run yet. We **compile** it, and then we **invoke** it.

```text
app = graph.compile()

result = app.invoke({"dish": "pizza"})
print(result)
```

```text
{'dish': 'pizza', 'status': 'pizza is ready', 'bill': 250}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).
