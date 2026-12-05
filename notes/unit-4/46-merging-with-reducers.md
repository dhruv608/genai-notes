# Merging with Reducers

> Unit 4 · Agents with LangGraph · Lesson 11  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/merging-with-reducers/)

## The Problem: Three Nodes, One Key

All three checks write their score into the same state key, at the same time.

> `InvalidUpdateError: Can receive only one value per step`

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

## The Reducer: merge_score_dicts

A reducer tells LangGraph how to combine the updates instead of overwriting.

| Update arrives | safety_scores becomes |
|---|---|
| *the start* | `{}` |
| `{'toxicity': 50}` | `{'toxicity': 50}` |
| `{'copyright_risk': 85}` | `{'toxicity': 50, 'copyright_risk': 85}` |
| `{'cultural_insensitivity': 78}` | `{'toxicity': 50, 'copyright_risk': 85, 'cultural_insensitivity': 78}` |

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

## Other Reducers, and When to Use Parallel

You will meet two more reducers soon. Parallel flow is not always the right choice.

| Reducer | What it does | Used for |
|---|---|---|
| `merge_score_dicts` | merges dictionaries (yours) | scores from parallel checks |
| `operator.add` | a ready-made reducer from Python: it joins lists | collecting results from parallel nodes into one list |
| `add_messages` | a ready-made reducer from LangGraph: it adds chat messages | chat history. `MessagesState` uses it. |

| Use parallel flow when… | Be careful when… |
|---|---|
| the steps do not need each other's results | one step needs another's output: that is sequential |
| you need all the results before moving on | the model API has a rate limit: three calls at once may be refused |
| waiting time matters | the parallel nodes write the same key and you forgot the reducer |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

## Quick Revision

The whole lesson on one page.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).

LangGraph docs

[Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API: reducers](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/merging-with-reducers/).
