# Why LangGraph?

> Unit 4 · Agents with LangGraph · Lesson 1  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/why-langgraph/)

## The Problem: Real Tasks Are Not Straight Lines

So far every app we built went in one direction: prompt, model, parser. Real tasks are messier.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-langgraph/).

## Four Levels of AI Apps

We have already climbed three steps. LangGraph is the fourth.

| Level | What it is | The flow | The limit |
|---|---|---|---|
| **GenAI** | one prompt, one answer | `prompt → LLM → text` | no memory, no tools |
| **LangChain** | steps joined in a chain | `prompt → LLM → parser` | moves forward only |
| **Tool calling** | the model picks tools in a loop | `think → act → observe` | one loop, little control |
| **LangGraph** | you draw the whole flow | steps, loops, memory, pauses | you design it, so it takes more work |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-langgraph/).

## What Is LangGraph?

> **Definition.** **LangGraph** is a library for building AI apps as a **graph**: steps joined by arrows, with a shared notebook that every step can read and write.

It has three building blocks.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-langgraph/).
