# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## The Idea: A Restaurant

Think of a small restaurant. One order passes through two people. This is a tiny graph.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Creating the State

The state is the shared data of the graph. We describe it with a small class. LangGraph accepts a few kinds of class, and the tabs below show each one. The list under the tabs says which one to use.

**TypedDict**

```python
from typing import TypedDict

class State(TypedDict):
    dish: str
    status: str
    bill: int
```

*The simplest way: a class that lists the keys and their types. Most LangGraph code uses this one.*

**Pydantic**

```python
from pydantic import BaseModel, field_validator

class State(BaseModel):
    dish: str
    status: str = ""
    bill: int

    @field_validator("bill")
    @classmethod
    def bill_positive(cls, v):
        if v < 0:
            raise ValueError("bill must be positive")
        return v
```

*The same keys, but it checks the data. Here, a negative bill raises an error.*

**MessagesState**

```python
from langgraph.graph import MessagesState

class State(MessagesState):
    table_no: int
    language: str
```

*A ready-made state for chat. It already has a messages list, so we only add our own keys next to it.*
