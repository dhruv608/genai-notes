# State Types & Reducers

> Unit 4 · Agents with LangGraph · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/state-types-reducers/)

## Four Ways to Write the State

The state is a class that lists the keys. LangGraph accepts four kinds of class. Your `01_states.py` shows all four.

| Way | Use it when |
|---|---|
| `TypedDict` | you want it simple. Most graphs use this. |
| Pydantic `BaseModel` | the data must be checked, for example a score that must be positive. |
| `@dataclass` | you want default values. |
| `MessagesState` | you are building a chatbot and want the message list ready made. |

```text
class State(TypedDict):
    topic:str
    summary:str
    score:str
```

```text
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

```text
from dataclasses import dataclass , field

@dataclass
class State():
    topic:str =""
    score :int=0
    messages :list = field(default_factory=list)
```

```text
from langgraph.graph import MessagesState

class State(MessagesState):
    user_name:str
    language:str
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/state-types-reducers/).

## Overwrite or Merge? Reducers

By default, a new value **replaces** the old one. Sometimes that loses data.

```text
def merge_score_dicts(existing : dict , newUpdate:dict) -> dict:
    if existing is None:
        return newUpdate
    return {**existing, **newUpdate}

class AnlayzerState(TypedDict):
    raw_text : str
    safety_scores :Annotated[dict[str,int],merge_score_dicts]
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/state-types-reducers/).

## Quick Revision

The whole lesson on one page.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/state-types-reducers/).

LangGraph docs

[Graph API: state and reducers](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/state-types-reducers/).
