# Parallel Workflow

> Unit 4 · Workflows with LangGraph · Lesson 7  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/parallel-workflow/)

## 1. What Is a Parallel Workflow?

> **Definition.** A **parallel workflow** is a graph where several nodes run **at the same time**. One step **fans out** to many, and they **fan in** again.

> **Fan-out:** one step leads to several steps. **Fan-in:** those steps come back together. The graph waits for the slowest one.

> **You have seen this idea before.** In the LangChain Runnables lesson, `RunnableParallel` ran several chains at once on the same input. LangGraph does the same inside a graph, where all the branches share one state.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 2. Our Example: Three Safety Checks

Here is what we will build.

> **Before a video script goes out, we check it three ways.** Each check is a model call that returns a score from 0 (safe) to 100 (risky). The three checks do not need each other, so they can run at the same time. In the LangGraph docs, this shape is called **parallelization**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 3. Build It: The State and the Three Nodes

Each check is a node with its own prompt, and its own key in the state.

```text
"""State: one key per check, so the parallel nodes never write the same key"""
class AnlayzerState(TypedDict):
    raw_text : str
    toxicity : int
    copyright_risk : int
    cultural_insensitivity : int
```

```text
"""Score: the shape of one model answer, a number and not a sentence"""
class Score(BaseModel):
    score : int
```

```text
def toxicity_node(state :AnlayzerState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Analyze the following text for profanity, aggression, hate speech, or toxicity.
Give a score from 0 to 100, where 0 means perfectly clean and 100 means highly toxic.

Text:
{raw_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"raw_text":state["raw_text"]})
    return {"toxicity":result.score}
```

> **The other two nodes look the same.** Only the prompt and the key change. Each node writes its **own key**, so the three nodes never write the same one.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 4. Build It: Connect the Branches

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

## 5. Run It and Read the Result

We invoke the graph and read the scores.

```text
sample_script = """
    Yo guys! Welcome back to the stream. Today I am going to show you how to hack into 
    your friend's system using a script I copied directly from an online forum. 
    Honestly, traditional security protocols are absolute garbage and anyone still using 
    them is an absolute idiot. Let's dive into the code!
    """
    
res = app.invoke({"raw_text":sample_script})
print("toxicity:", res["toxicity"])
print("copyright_risk:", res["copyright_risk"])
print("cultural_insensitivity:", res["cultural_insensitivity"])
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 6. When to Use Parallel Flow

Pick parallel flow only when it fits the job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).
