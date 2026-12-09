# Parallel Workflow

> Unit 4 · Workflows with LangGraph · Lesson 7  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/parallel-workflow/)

## 1. What Is a Parallel Workflow?

> **Definition.** A **parallel workflow** is a graph where several nodes run **at the same time**. One step **splits** into many, and they **come back together** again.

> **Split:** one step leads to several steps. **Join:** those steps come back together. The graph waits for the slowest one. Other books call this *fan-out* and *fan-in*.

> **You have seen this idea before.** In the LangChain Runnables lesson, `RunnableParallel` ran several chains at once on the same input. LangGraph does the same inside a graph, where all the branches share one state.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 2. Our Example: A Resume Checker

Here is what we will build.

> **Before a resume goes to a recruiter, we check it three ways.** Each check is a model call that returns a score from 1 (weak) to 10 (excellent). The three checks do not need each other, so they can run at the same time. In the LangGraph docs, this shape is called **parallelization**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 3. Build It: The State and the Three Nodes

Each check is a node with its own prompt, and its own key in the state.

```text
"""State: one key per check, so the parallel nodes never write the same key"""
class ResumeState(TypedDict):
    resume_text : str
    skills_score : int
    experience_score : int
    clarity_score : int
```

```text
"""Score: the shape of one model answer, a number and not a sentence"""
class Score(BaseModel):
    score : int = Field(description="A whole number from 1 to 10")
```

```text
def skills_node(state :ResumeState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Read the following resume and judge how strong and relevant the technical skills are.
Give a score from 1 to 10, where 1 means weak and 10 means excellent.

Resume:
{resume_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"resume_text":state["resume_text"]})
    return {"skills_score":result.score}
```

> **The other two nodes look the same.** Only the prompt and the key change. Each node writes its **own key**, so the three nodes never write the same one.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 4. Build It: Connect the Branches

Then we connect the three nodes.

```text
builder = StateGraph(ResumeState)

builder.add_node("skills_node",skills_node)
builder.add_node("experience_node",experience_node)
builder.add_node("clarity_node",clarity_node)

builder.add_edge(START ,"skills_node")
builder.add_edge(START ,"experience_node")
builder.add_edge(START ,"clarity_node")

builder.add_edge("skills_node",END)
builder.add_edge("experience_node",END)
builder.add_edge("clarity_node",END)

app = builder.compile()
```

> **Only the shape of the edges is new.** The nodes, the state and `compile()` work as before. The run finishes only when all three nodes are done.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 5. Run It and Read the Result

We invoke the graph and read the scores.

```text
sample_resume = """
    Riya Sharma. BCA student.
    Skills: Python, SQL, basic LangChain.
    Built a college chatbot with RAG.
    2 month internship.
    I am hard working and good in many things, looking for a job where I can grow.
    """

res = app.invoke({"resume_text":sample_resume})
print("skills_score:", res["skills_score"])
print("experience_score:", res["experience_score"])
print("clarity_score:", res["clarity_score"])
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

## 6. When to Use Parallel Flow

Pick parallel flow only when it fits the job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/parallel-workflow/).
