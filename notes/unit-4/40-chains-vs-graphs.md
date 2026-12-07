# Chains vs Graphs

> Unit 4 · Agents with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/chains-vs-graphs/)

## Same Job, Two Ways

Take the blog post job again: write it, review it, show it. Let us build it as a chain, and then as a graph.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chains-vs-graphs/).

## Three Things a Chain Cannot Do

The chain works for a straight line. It fails the moment the job needs more.

| The job needs… | A chain | A graph |
|---|---|---|
| **Another try** after a mistake | cannot go back | an edge can lead back to an earlier step |
| **Shared notes** between steps | each step only gets the output of the one before | one shared state that every step reads and writes |
| **Waiting** for a human | cannot stop in the middle | the graph can pause, and continue later with the saved state |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chains-vs-graphs/).

## Head to Head

The same comparison, one row at a time.

|  | LangChain chain | LangGraph graph |
|---|---|---|
| **Shape** | a line that moves forward | any shape, with loops allowed |
| **Next step** | fixed by the pipe `\|` | chosen by edges, including conditions |
| **Data between steps** | the output of the last step | one shared state |
| **Memory across messages** | you add it by hand | built in: the graph saves its state (a checkpointer) |
| **Human approval** | hard to add | built in: `interrupt()` pauses the graph |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chains-vs-graphs/).

## Which One Should I Use?

A graph is not always better. It is more work, so use it only when you need it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chains-vs-graphs/).

## Quick Revision

The whole lesson on one page.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chains-vs-graphs/).

LangGraph docs

[LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)

[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
