# Reducers: Combining Results

> Unit 4 · Workflows with LangGraph · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/reducers-combining-results/)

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

## The Problem: Three Nodes, One Key

All three checks write their score into the same state key, at the same time.

> `InvalidUpdateError: Can receive only one value per step`

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

## When to Use Parallel Flow

Pick parallel flow only when it fits the job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/reducers-combining-results/).
