# Problems LangGraph Solves

> Unit 4 · Workflows with LangGraph · Lesson 1  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/problems-langgraph-solves/)

## The Problem: Real Tasks Are Not Straight Lines

So far every app we built went in one direction: prompt, model, parser. Real tasks are messier.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/problems-langgraph-solves/).

## Real Workflows

Here are four workflows you can build, like the ones in n8n. Each one needs something a straight flow does not have.

> **Can LangChain do these?** A simple version, yes. But the decision, the loop, the parallel steps and the wait for a person need more control. That control is what LangGraph adds.

> **You will hear the word “agentic”.** It sounds big, but the idea is simple: several LLM calls, each with its own system prompt, joined together in a workflow. LangGraph is the tool that joins them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/problems-langgraph-solves/).
