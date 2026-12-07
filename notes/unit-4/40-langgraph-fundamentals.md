# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## The Problem: Steps Need to Share Data

Our graph has many steps. A step in the middle often needs something that an earlier step made.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## What Is State?

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

Our small graph has three keys. Watch them fill up, step by step.

```text
class State(TypedDict):
    name: str
    greeting: str
    loud: str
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

## A Node Returns Only What It Changes

A node is a normal Python function. It receives the **whole** state, but it returns only the keys it wants to change.

```text
def greet(state: State):
    return {"greeting": "Hello " + state["name"]}

def shout(state: State):
    return {"loud": state["greeting"].upper() + "!"}
```

> **By default, what a node returns replaces the old value of that key.** This is fine for a single value. When a key must collect many values, we use a reducer. We learn it with parallel steps.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Nodes and Edges: Someone Must Run the Steps in Order

We have a state and two functions. Who decides which one runs first?

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Node: A Function With a Name

A **node** is a normal Python function. It takes the state and returns the keys it changed. We add it to the graph with a name.

```text
def greet(state: State):
    return {"greeting": "Hello " + state["name"]}

def shout(state: State):
    return {"loud": state["greeting"].upper() + "!"}

graph = StateGraph(State)

graph.add_node("greet", greet)
graph.add_node("shout", shout)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Edge: An Arrow

> **Definition.** An **edge** is an arrow from one node to the next. **START** and **END** are two special names: the graph begins at START and stops at END.

```text
graph.add_edge(START, "greet")
graph.add_edge("greet", "shout")
graph.add_edge("shout", END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## compile and invoke: Run the Graph

The blueprint cannot run yet. We **compile** it, and then we **invoke** it.

```text
app = graph.compile()

result = app.invoke({"name": "Dhruv"})
print(result)
```

```text
{'name': 'Dhruv', 'greeting': 'Hello Dhruv', 'loud': 'HELLO DHRUV!'}
```

> **To see the graph:** print `app.get_graph().draw_mermaid()` and paste the text at mermaid.live. It draws the same picture as above.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).
