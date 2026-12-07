# Overwrite or Merge

> Unit 4 · Workflows with LangGraph · Lesson 6  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/overwrite-or-merge/)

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/overwrite-or-merge/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/overwrite-or-merge/).
