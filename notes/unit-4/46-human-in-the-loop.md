# Human-in-the-Loop

> Unit 4 · Workflows with LangGraph · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/human-in-the-loop/)

## 1. The Problem: Some Steps Need a Person

Some actions are risky: posting, paying, deleting.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 2. The Idea: Pause, Ask, Resume

> **Definition.** **Human-in-the-loop** means the graph stops at a chosen node, waits for a person, and continues with their answer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 3. interrupt and Command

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

> **Careful: the node runs again.** When the graph resumes, the paused node starts again from its first line. So anything before `interrupt()` in that node runs twice. Put actions like sending an email or posting after the pause, or in a later node.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 4. The Gate: Approve or Revise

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
```

> **The gate is a conditional edge.** Approved: `END`. Not approved: back to `writer`, which sees the feedback in the state.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 5. Run It: Pause, Feedback, Approve

We run the graph, answer twice, and watch where it stops.

```text
while True:
    state_snapshot = app.get_state(config)

    if not state_snapshot.next:
        break
    current_draft = state_snapshot.values.get("draft")
    print(f"[AI GENERATED DRAFT]:\n\n{current_draft}")

    feedback = input("\nType 'approve' to publish, OR type your feedback/changes:\n> ").strip()
    result = app.invoke(Command(resume=feedback),config=config)
```

```text
Enter LinkedIn Topic: Why sleep matters for students
[AI GENERATED DRAFT]:

Think you can cram the night before a test and still ace it? Think again.
...
So before you pull another all-night session, ask yourself: How many hours
of sleep do you get before an exam, and how does it affect your performance?

Type 'approve' to publish, OR type your feedback/changes:
> make it shorter

 Human requested changes: 'make it shorter'. Sending back to AI Writer...
[AI GENERATED DRAFT]:

Think you can cram the night before a test and still ace it? Think again.
...
So before another all-night session, ask: How many hours of sleep do you
get before an exam, and how does it affect your performance?

Type 'approve' to publish, OR type your feedback/changes:
> approve
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

LangGraph docs

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Human in the loop](https://docs.langchain.com/oss/python/langgraph/add-human-in-the-loop)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).
