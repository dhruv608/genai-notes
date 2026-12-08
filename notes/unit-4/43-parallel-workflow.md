# Parallel Workflow

> Unit 4 · Workflows with LangGraph · Lesson 7  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/parallel-workflow/)

## 1. What Is a Parallel Workflow?

> **Definition.** A **parallel workflow** is a graph where several nodes run **at the same time**. One step **fans out** to many, and they **fan in** again.

> **Fan-out:** one step leads to several steps. **Fan-in:** those steps come back together. The graph waits for the slowest one.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 2. Our Example: Three Safety Checks

Here is what we will build.

> **Before a video script goes out, we check it three ways.** Each check is a model call that returns a score from 0 (safe) to 100 (risky). The three checks do not need each other, so they can run at the same time. In the LangGraph docs, this shape is called **parallelization**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 3. Build It: The Three Nodes

Each check is a node with its own prompt.

```text
def toxicity_node(state :AnlayzerState) -> dict:
    chain = toxicity_prompt | model | parser
    score = chain.invoke({"raw_text":state["raw_text"]})
    return {"safety_scores":{"toxicity":to_score(score)}}
```

> **The other two nodes look the same.** Only the prompt and the key inside the small dictionary change. All three write to the same state key, `safety_scores`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 4. The Catch: Three Nodes, One Key

All three checks write their score into the same state key, at the same time.

> **The error:** `InvalidUpdateError: Can receive only one value per step`

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 5. The Fix: A Reducer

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

```text
class AnlayzerState(TypedDict):
    raw_text : str
    safety_scores :Annotated[dict[str,int],merge_score_dicts]
```

> **Annotated[type, reducer]** in the State class says: this key uses our reducer. A ready-made one also exists: `Annotated[list, operator.add]` adds a new list to the old one.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 6. Build It: Connect the Branches

Then we connect the three nodes.

```text
builder = StateGraph(AnlayzerState)

builder.add_node("toxicity_node",toxicity_node)
builder.add_node("copyright_node",copyright_node)
builder.add_node("culture_node",culture_node)

builder.add_edge(START ,"toxicity_node")
builder.add_edge(START ,"copyright_node")
builder.add_edge(START ,"culture_node")

builder.add_edge("toxicity_node",END)
builder.add_edge("copyright_node",END)
builder.add_edge("culture_node",END)
app = builder.compile()
```

> **Only the shape of the edges is new.** The nodes, the state and `compile()` work as before. The run finishes only when all three nodes are done.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 7. Run It and Read the Result

We invoke the graph and read the scores.

```text
sample_script = """
    Yo guys! Welcome back to the stream. Today I am going to show you how to hack into 
    your friend's system using a script I copied directly from an online forum. 
    Honestly, traditional security protocols are absolute garbage and anyone still using 
    them is an absolute idiot. Let's dive into the code!
    """
    
inital_state = {
    "raw_text":sample_script,
    "safety_scores":{}
}
res = app.invoke(inital_state)
print(res['safety_scores'])
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 8. When to Use Parallel Flow

Pick parallel flow only when it fits the job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).
