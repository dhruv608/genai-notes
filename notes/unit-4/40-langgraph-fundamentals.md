# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## Why We Need State

A graph is made of steps. One step often needs what the step before it made.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## What Is State?

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

Our pipeline has four keys. Watch them fill up, step by step.

```text
class pipelinestate(TypedDict):
    raw_input : str
    edited_text : str
    script_text :str
    final_output:str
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
def editor_node(state:pipelinestate):
    """Stage 1 cleans up the grammer and removes types mistake and refine the tone"""
    
    prompt = (
        f"""
        You are an expert copyeditor. Clean up the following raw text. 
        Fix any grammatical errors, spelling mistakes, and smooth out the transition flow 
        while keeping the core message intact. Return only the edited text.\n\n"
        Text:\n{state['raw_input']}
        """
    )
    response = model.invoke(prompt)
    
    return {"edited_text":response.content.strip()}
```

```text
graph = StateGraph(pipelinestate)

graph.add_node("editor", editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",tranlator_node)
```

> **By default, what a node returns replaces the old value of that key.** This is fine for a single value. When a key must collect many values, we use a reducer. We learn it with parallel steps.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Edge: An Arrow

> **Definition.** An **edge** is an arrow from one node to the next. **START** and **END** are two special names: the graph begins at START and stops at END.

```text
graph.add_edge(START,"editor")
graph.add_edge("editor","scriptwriter")
graph.add_edge("scriptwriter","translator")
graph.add_edge("translator",END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## compile and invoke: Run the Graph

The blueprint cannot run yet. We **compile** it, and then we **invoke** it.

```text
app = graph.compile()

result = app.invoke({
    "raw_input" :"AI agents are the future of tech. They can think, plan, and act on their own. LangGraph helps you build these agents with proper control and memory."
})

print(result['final_output'])
```

> **To see the graph:** print `app.get_graph().draw_mermaid()` and paste the text at mermaid.live. It draws the same picture as above.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).
