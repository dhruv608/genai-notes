# LangGraph Fundamentals

> Unit 4 · Workflows with LangGraph · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/langgraph-fundamentals/)

## The Idea: A Restaurant

Think of a small restaurant. One order passes through two people. This is a tiny graph.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 1: The State

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

The order slip has three lines. Watch them fill up, step by step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 2: Write the Nodes

A **node** is one step of the graph. It is a normal Python function. The kitchen is a node, and so is the cashier.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 3: Put the Nodes in a Graph

We make an empty graph, then add each node with a name.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 4: Connect Them with Edges

The nodes are in the graph. Now we draw the arrows between them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).

## Step 5: Compile and Run

The graph is ready. Now we build it into an app and run it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/langgraph-fundamentals/).
