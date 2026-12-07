# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## Why We Need State

A graph is made of steps. One step often needs what the step before it made.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## What Is State?

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

Our small graph has three keys. Watch them fill up, step by step.

```text
class State(TypedDict):
    price: float
    with_tax: float
    final_price: float
```

> **Nothing is passed by hand.** Each step reads a key that an earlier step wrote. The state carries the work from step to step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Creating the State

The state is a class that lists the keys. LangGraph accepts a few kinds of class. They all hold the same keys, so pick one and move on. The list under the tabs says which one to use.

**TypedDict**

```bash
pip install langgraph
```

```python
from typing import TypedDict

class State(TypedDict):
    topic:str
    summary:str
    score:str
```

*The simplest way: a class that lists the keys and their types. Most LangGraph code uses this one.*

**Pydantic**

```bash
pip install langgraph pydantic
```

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

```bash
pip install langgraph
```

```python
from langgraph.graph import MessagesState

class State(MessagesState):
    user_name:str
    language:str
```

*A ready-made state for chat. It already has a messages list, so we only add our own keys next to it.*

## Nodes and Edges: The Steps and the Arrows

We have the state. Now we need the steps and the arrows between them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Node: A Function With a Name

A **node** is one step of the graph. It is a normal Python function. We add it to the graph with a name.

```text
def add_tax(state: State):
    return {"with_tax": state["price"] * 1.18}

graph = StateGraph(State)

graph.add_node("add_tax", add_tax)
graph.add_node("apply_discount", apply_discount)
```

> **By default, what a node returns replaces the old value of that key.** This is fine for a single value. When a key must collect many values, we use a reducer. We learn it with parallel steps.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Edge: An Arrow

> **Definition.** An **edge** is an arrow from one node to the next. **START** and **END** are two special names: the graph begins at START and stops at END.

```text
graph.add_edge(START, "add_tax")
graph.add_edge("add_tax", "apply_discount")
graph.add_edge("apply_discount", END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## compile and invoke: Run the Graph

The blueprint cannot run yet. We **compile** it, and then we **invoke** it.

```text
app = graph.compile()

result = app.invoke({"price": 1000})
print(result)
```

```text
{'price': 1000, 'with_tax': 1180.0, 'final_price': 1080.0}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).
