# Build and Run

> Unit 4 · Workflows with LangGraph · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/build-and-run/)

## Putting the Graph Together

You already know these lines from the Building a Graph lesson. Here is the full pipeline.

```text
graph = StateGraph(pipelinestate)

graph.add_node("editor", editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",tranlator_node)

graph.add_edge(START,"editor")
graph.add_edge("editor","scriptwriter")
graph.add_edge("scriptwriter","translator")
graph.add_edge("translator",END)
```

> **Three nodes, four edges.** `START` to the editor, then each node to the next, and the translator to `END`. The order of the edges is the order of the work.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-and-run/).

## Run It and Read the Result

We invoke the graph with only the raw text.

```text
app = graph.compile()
result = app.invoke({
    "raw_input" :"AI agents are the future of tech. They can think, plan, and act on their own. LangGraph helps you build these agents with proper control and memory."
})

print(result['final_output'])
```

> **invoke returns the whole final state.** It holds all four keys, so you can print any middle step, such as `result['edited_text']`, to see what a node did. `print(result['final_output'])` shows only the last one.

> **Use a sequential workflow when the steps always run in the same order,** for example clean up, rewrite, then format. If a step may need a retry, or the path depends on the result, you need a loop or a conditional edge instead.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-and-run/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-and-run/).
