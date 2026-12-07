# What Is LangGraph?

> Unit 4 · Workflows with LangGraph · Lesson 2  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/what-is-langgraph/)

## What Is LangGraph?

> **Definition.** **LangGraph** is a framework for building AI apps as a **graph**: steps joined by arrows, with a shared notebook that every step can read and write.

Both are free and open source. LangChain and LangGraph work together. **LangChain** gives the building blocks (model, prompt, parser, tools). **LangGraph** controls the flow between them (loops, branches, parallel steps, memory).

Here is a small example. A writer writes an answer. A checker reads it. If the answer is bad, the graph goes back to the writer. A chain cannot go back like this.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-langgraph/).

## Chain or LangGraph?

A graph is not always better. It is more work, so use it only when you need it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-langgraph/).
