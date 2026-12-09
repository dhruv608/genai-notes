# Human-in-the-Loop

> Unit 4 · Workflows with LangGraph · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/human-in-the-loop/)

## 1. The Problem: Some Steps Need a Person

Some actions are risky: posting, paying, deleting.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 2. Pause and Play: interrupt and Command

> **Definition.** **Human-in-the-loop** means the graph stops at a chosen node, waits for a person, and continues with their answer.

```text
human_input = interrupt(state["draft"])                        # pause: the draft goes out, the node waits

res = app.invoke(Command(resume=feedback), config=config)      # play: the answer goes back in
```

> **A checkpointer is required.** The pause is saved in the state, so the graph needs `MemorySaver` and a `thread_id`, the same as in the Memory lesson. `interrupt` returns whatever the person sends with `Command(resume=...)`.

> **Careful: the node runs again.** When the graph resumes, the paused node starts again from its first line. So anything before `interrupt()` in that node runs twice. Put actions like sending an email or posting after the pause, or in a later node.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 3. The Gate: Approve or Revise

After the review, a conditional edge decides what happens next.

```text
def human_decision_gate(state:State)->str:
    if state["is_approved"]:
        return END
    return "writer"
```

> **The gate is a conditional edge.** Approved: `END`. Not approved: back to `writer`, which sees the feedback in the state.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

## 4. Run It: Pause, Feedback, Approve

We run the graph, answer twice, and watch where it stops.

```text
res = app.invoke(initial_state, config=config)      # writes a draft, then pauses

while not res["is_approved"]:                       # not approved yet
    print(res["draft"])
    feedback = input("Type 'approve' to publish, OR type your feedback/changes:\n> ")
    res = app.invoke(Command(resume=feedback), config=config)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).

LangGraph docs

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Human in the loop](https://docs.langchain.com/oss/python/langgraph/add-human-in-the-loop)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/human-in-the-loop/).
