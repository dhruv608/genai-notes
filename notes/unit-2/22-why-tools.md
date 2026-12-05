# Why Tools?

> Unit 2 · Build with LangChain · Lesson 15  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/why-tools/)

## 1. Have You Seen This?

You ask ChatGPT for today's Bitcoin price. It says "Searching the web…" and then answers. Where did that answer come from?

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-tools/).

## 2. The Model Does Not Know This

A model learns from text up to a cutoff date. Nothing after that is inside it. Weather, Bitcoin and stock prices change every minute.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-tools/).

## 3. So How Does It Answer?

It asks us to fetch the data from a third-party API. The helper that does this is called a **tool**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-tools/).

## 4. What Is a Tool?

> **Definition.** A **tool** is a **Python function** the LLM can **ask us to run**. The LLM never runs it. Our code does.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/why-tools/).
