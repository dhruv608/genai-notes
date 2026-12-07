# Building a Graph

> Unit 4 · Workflows with LangGraph · Lesson 6  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/building-a-graph/)

## The Problem: Someone Must Run the Steps in Order

We have a state and some node functions. Now, who decides which one runs first, and what comes next?

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

## add_node: Give Each Function a Name

A graph starts as an empty blueprint. We give it the state, and then we add each node with a name.

```text
graph = StateGraph(pipelinestate)

graph.add_node("editor", editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",tranlator_node)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

## add_edge: Draw the Arrows

> **Definition.** **START** and **END** are two special names. The graph begins at START and stops at END.

An edge is one arrow from one node to the next.

```text
graph.add_edge(START,"editor")
graph.add_edge("editor","scriptwriter")
graph.add_edge("scriptwriter","translator")
graph.add_edge("translator",END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

## compile and invoke: Run the Graph

The blueprint cannot run yet. We **compile** it, and then we **invoke** it.

```text
app = graph.compile()
result = app.invoke({
    "raw_input" :"AI agents are the future of tech. They can think, plan, and act on their own. LangGraph helps you build these agents with proper control and memory."
})
```

> **To see the graph:** print `app.get_graph().draw_mermaid()` and paste the text at mermaid.live. It draws the same picture as above.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).
