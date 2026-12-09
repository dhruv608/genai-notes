# Loop Workflow

> Unit 4 · Workflows with LangGraph · Lesson 9  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/loop-workflow/)

## 1. The Problem: One Try Is Not Enough

One try is rarely enough, so we add a review step.

> **This is a loop.** In the LangGraph docs, the same shape is called *evaluator-optimizer*.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## 2. The Idea: Reflection

> **Definition.** **Reflection** means one step writes, another step reviews, and the review is used to rewrite. The loop repeats until the work is good enough.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## 3. The Writer and the Reviewer

Each node has one job, and its own temperature.

```text
writer_chain = writer_prompt | writer_llm | StrOutputParser()
reviewer_chain = reviewer_prompt | reviewer_llm.with_structured_output(ReviewerFeedback)

def writer_node(state:State)->dict:
    draft = writer_chain.invoke(state)
    return {"draft":draft,"attempt":state["attempt"] + 1}

def reviewer_node(state:State)->dict:
    review = reviewer_chain.invoke(state)
    return {"reviewer_feedback":review.feedback,"is_approved":review.is_approved}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## 4. The Stop Rule

A loop must always know when to stop.

```text
def quality_gate(state:State):
    if state["is_approved"] or state["attempt"] >= 3:
        return END
    return "writer"
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## 5. Run It: Watch the Attempts

We start with a topic, an empty draft and attempt 0.

```text
graph = StateGraph(State)

graph.add_node("writer",writer_node)
graph.add_node("reviewer",reviewer_node)

graph.add_edge(START , "writer")
graph.add_edge("writer","reviewer")
graph.add_conditional_edges("reviewer",quality_gate)

app = graph.compile()

initial_state = {
        "topic": topic,
        "draft": "",
        "reviewer_feedback": "",
        "is_approved": False,
        "attempt": 0,
}

res = app.invoke(initial_state)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).
