# Parallel Workflow

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/parallel-workflow/)

## The Problem: Slow, Independent Checks

Before a video script goes out, we check it three ways. In the LangGraph docs, this shape is called **parallelization**.

> **Try it:** three nodes that each waited one second finished in about one second in total, not three.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## Fan-Out and Fan-In: The Shape

> **Definition.** **Fan-out** means one node leads to several nodes that run at the same time. **Fan-in** means those nodes come back together.

```text
builder.add_edge(START ,"toxicity_node")
builder.add_edge(START ,"copyright_node")
builder.add_edge(START ,"culture_node")

builder.add_edge("toxicity_node",END)
builder.add_edge("copyright_node",END)
builder.add_edge("culture_node",END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## The Three Checks

Each check is a node with its own prompt. Each one returns a score from 0 to 100.

```text
def to_score(text:str) -> int:
    """LLM returns text like '85' or '85.' -> pull out the number so state really holds an int"""
    match = re.search(r"\d+", text)
    return int(match.group()) if match else -1

def toxicity_node(state :AnlayzerState) -> dict:
    chain = toxicity_prompt | model | parser
    score = chain.invoke({"raw_text":state["raw_text"]})
    return {"safety_scores":{"toxicity":to_score(score)}}
```

> **Every node writes to the same key, `safety_scores`,** but with a different small dictionary inside. That is the problem for the next lesson tab.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## Overwrite or Merge?

Two nodes write the same key. What does the state keep?

```text
class Overwrite(TypedDict):
    notes: list

class Merge(TypedDict):
    notes: Annotated[list, operator.add]

def first(state):
    return {"notes": ["from first"]}

def second(state):
    return {"notes": ["from second"]}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## A Reducer Is Just a Function

A reducer takes the old value and the new value, and returns what to keep.

```text
overwrite: {'notes': ['from second']}
merge:     {'notes': ['from first', 'from second']}
```

```text
print("overwrite:", run(Overwrite))
print("merge:    ", run(Merge))
```

```text
def add(existing, update):
    return existing + update
```

> **Why do we need it?** Chat messages must be added to the history, not replace it. And when several nodes run at the same time and write the same key, LangGraph needs a rule to combine them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## The Problem: Three Nodes, One Key

All three checks write their score into the same state key, at the same time.

> `InvalidUpdateError: Can receive only one value per step`

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## The Reducer: merge_score_dicts

A reducer tells LangGraph how to combine the updates instead of overwriting.

```text
def merge_score_dicts(existing : dict , newUpdate:dict) -> dict:
    if existing is None:
        return newUpdate
    return {**existing, **newUpdate}

class AnlayzerState(TypedDict):
    raw_text : str
    safety_scores :Annotated[dict[str,int],merge_score_dicts]
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## Run It and Read the Result

We start with an empty dictionary and invoke the graph.

```text
inital_state = {
    "raw_text":sample_script,
    "safety_scores":{}
}

res = app.invoke(inital_state)
print(res['safety_scores'])
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## When to Use Parallel Flow

Pick parallel flow only when it fits the job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).
