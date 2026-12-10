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

> **Why does it need a saver?** When `interrupt()` stops the graph, `invoke` finishes and gives control back to your code. So something must remember where the graph stopped and what the state was. That is a checkpoint, and `MemorySaver` stores it.**It is a bookmark.** `interrupt` closes the book, the saver keeps the bookmark, and `Command(resume=...)` opens the book at the bookmark.**How it finds it.** The `thread_id` in `config` says which bookmark to use.**How long it lasts.** `MemorySaver` lives in RAM, so it works while the program runs. A real saver (SQLite, Postgres) keeps it in a database, so the person can answer hours later.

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
