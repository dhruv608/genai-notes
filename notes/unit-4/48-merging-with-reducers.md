# Merging with Reducers

> Unit 4 · Workflows with LangGraph · Lesson 12  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/merging-with-reducers/)

## The Problem: Three Nodes, One Key

All three checks write their score into the same state key, at the same time.

> `InvalidUpdateError: Can receive only one value per step`

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

## When to Use Parallel Flow

Pick parallel flow only when it fits the job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).
