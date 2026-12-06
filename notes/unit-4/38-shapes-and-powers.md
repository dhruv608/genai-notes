# Shapes and Powers

> Unit 4 · Agents with LangGraph · Lesson 2  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/shapes-and-powers/)

## Six Shapes and Three Powers

A shape is how the steps are joined. A power is something any shape can have. We build them one by one.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/shapes-and-powers/).

## Which Workflow for Which Job?

Choose by the shape of the job.

| Workflow | Kind | Also called | Shape | Good for |
|---|---|---|---|---|
| **Sequential** | Shape | Prompt chaining | a straight line | fixed steps: clean up, rewrite, format |
| **Parallel** | Shape | Parallelization | split and merge | independent checks that can run together |
| **Routing** | Shape | Routing | a fork | one assistant, many kinds of questions |
| **Orchestrator-worker** | Shape | Orchestrator-worker | plan, many workers, join | a list of parts that is only known while running |
| **Loop** | Shape | Evaluator-optimizer | a cycle | write, review, rewrite until the quality is good |
| **Agent** | Shape | Agent | a loop with tools | open jobs where the model must pick the steps |
| **Memory** | Power | Persistence | a cycle that remembers | support bots and personal assistants |
| **Human in the loop** | Power | Interrupts | a graph that can pause | risky actions: payments, deleting data, approvals |
| **Streaming** | Power | Streaming | chunks while it runs | progress and chat that types as it goes |

> **A shape** is how the steps are joined. **A power** is something any shape can have: it can remember, wait for a person, or show its progress.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/shapes-and-powers/).

## Quick Revision

The whole lesson on one page.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/shapes-and-powers/).

LangGraph docs

[LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
