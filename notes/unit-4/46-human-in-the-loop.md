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
"""interrupt() pauses the graph here and waits for a human"""
def human_node(state:State)->dict:
    human_input= interrupt({
        "message":"please review the draft below",
        "draft":state["draft"]
    })
    is_approved = human_input.strip().lower() == "approve"

    return {
        "human_feedback":human_input,
        "is_approved":is_approved
    }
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
    return "writer"
```

> **The gate is a conditional edge.** Approved: `END`. Not approved: back to `writer`, which sees the feedback in the state.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 5. Run It: Pause, Feedback, Approve

We run the graph, answer twice, and watch where it stops.

```text
state_snapshot = app.get_state(config)
if not state_snapshot.next:      # nothing is waiting: the graph is finished
    break
...
feedback = input("Type 'approve' to publish, OR type your feedback/changes:
> ")
app.invoke(Command(resume=feedback), config=config)
```

```text
Enter LinkedIn Topic: Why sleep matters for students
[AI GENERATED DRAFT]:

Imagine acing your exams while feeling energized, not exhausted. The truth? Sleep is the secret sauce
behind every top‑performing student. During those 7‑8 hours, the brain consolidates memory, sharpens
focus, and repairs the mental fatigue that cramming creates. ...
So next time you consider pulling an all‑night, remember: your brain is a rechargeable battery, and sleep
is the charger. How will you prioritize rest to maximize your learning?

Type 'approve' to publish, OR type your feedback/changes:
> make it shorter
[AI GENERATED DRAFT]:

Imagine acing exams while feeling energized, not exhausted. The truth? Sleep is the secret sauce behind
every top‑performing student. In 7‑8 hours, the brain consolidates memory, sharpens focus, and repairs
the fatigue of cramming. ...
So next time you consider pulling an all‑night, remember: your brain is a rechargeable battery and sleep
is the charger. How will you prioritize rest to maximize your learning?

Type 'approve' to publish, OR type your feedback/changes:
> approve
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

LangGraph docs

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Human in the loop](https://docs.langchain.com/oss/python/langgraph/add-human-in-the-loop)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).
