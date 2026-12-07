# Human-in-the-Loop

> Unit 4 · Workflows with LangGraph · Lesson 16  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/human-in-the-loop/)

## The Problem: Some Steps Need a Person

Some actions are risky: posting, paying, deleting. A person should check first.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## The Idea: Pause, Ask, Resume

> **Definition.** **Human-in-the-loop** means the graph stops at a chosen node, waits for a person, and continues with their answer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## interrupt and Command

Two things do the work: one stops the graph, one restarts it.

```text
def human_node(state:State)->dict:
    human_input= interrupt({
        "message":"please review the draft below",
        "draft":state["draft"]
    })
    is_approved=human_input.strip().lower() in ["approve","approved","yes","y","ok"]

    return {
        "human_feedback":human_input,
        "is_approved":is_approved
    }

    result = app.invoke(Command(resume=feedback),config=config)
```

> **A checkpointer is required.** The pause is saved in the state, so the graph needs `MemorySaver` and a `thread_id`, the same as in the Memory lesson. `interrupt` returns whatever the person sends with `Command(resume=...)`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## The Gate: Approve or Revise

After the review, a conditional edge decides what happens next.

```text
def human_decision_gate(state:State)->str:
    if state["is_approved"]:
        return END
    else:
        print(f"\n Human requested changes: '{state['human_feedback']}'. Sending back to AI Writer...")
        return "writer"

workflow.add_edge(START,"writer")
workflow.add_edge("writer","human_review")
workflow.add_conditional_edges("human_review",human_decision_gate)
workflow.add_conditional_edges("human_review",human_decision_gate)
```

> **The gate is a conditional edge.** Approved: `END`. Not approved: back to `writer`, which sees the feedback in the state.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## Run It: Pause, Feedback, Approve

We run the graph, answer twice, and watch where it stops.

```text
run 1 -> paused at: ('human_review',)
         sent out: {'message': 'please review the draft below', 'draft': 'Draft about AI agents'}

resume with "make it shorter"
         paused again at: ('human_review',)
         new draft: Draft about AI agents (changed: make it shorter)

resume with "approve"
         paused at: ()   (finished)
         is_approved: True
```

> **Each answer moves the graph one step.** Feedback sends it back to the writer, so the draft changes and the graph pauses again. `approve` ends it: nothing is left to run. This run used a stand-in writer, so the draft text is simple.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

LangGraph docs

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Human in the loop](https://docs.langchain.com/oss/python/langgraph/add-human-in-the-loop)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).
