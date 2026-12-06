# Fan-Out and Fan-In

> Unit 4 · Agents with LangGraph · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/fan-out-and-fan-in/)

## The Problem: Slow, Independent Checks

Before a video script goes out, we check it three ways. In the LangGraph docs, this shape is called **parallelization**.

> **We tested this on your installed LangGraph.** Three nodes that each waited one second finished in about one second in total, not three.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fan-out-and-fan-in/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fan-out-and-fan-in/).

## The Three Checks

Each check is a node with its own prompt. Each one returns a score from 0 to 100.

| Node | It checks for | It writes |
|---|---|---|
| `toxicity_node` | profanity, aggression, hate speech | `{"toxicity": score}` |
| `copyright_node` | plagiarism or a trademark risk | `{"copyright_risk": score}` |
| `culture_node` | cultural insensitivity | `{"cultural_insensitivity": score}` |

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fan-out-and-fan-in/).
