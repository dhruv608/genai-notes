# Sequential Workflow

> Unit 4 · Workflows with LangGraph · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/sequential-workflow/)

## The Problem: One Big Prompt Does Too Much

We want to turn a rough text into a Hinglish video script. In the LangGraph docs, this shape is called **prompt chaining**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## The Idea: An Assembly Line

> **Definition.** A **sequential workflow** is a graph whose nodes run one after another in a fixed order. Each node reads what the one before it wrote, and writes its own result into the state.

> **Nothing is passed by hand.** Each node reads a key that an earlier node wrote. The state carries the work from step to step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## The Three Nodes

Each node has one job and its own role in the prompt.

```text
def scriptwriter_node(state:State):
    """Stage 2: Formats the clean text into an engaging video script style."""

    prompt = (
        "You are a charismatic YouTube content creator. Take this edited text and transform "
        "it into a highly engaging, punchy, conversational video script hook. Make it sound "
        "like a real person speaking passionately. Return only the script content.\n\n"
        f"Edited Text:\n{state['edited_text']}"
    )

    response = model.invoke(prompt)
    return {"script_text": response.content.strip()}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## Putting the Graph Together

You know the parts from the LangGraph Fundamentals lesson: state, nodes and edges. Here is the full pipeline in code.

```text
graph = StateGraph(State)

graph.add_node("editor", editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",tranlator_node)

graph.add_edge(START,"editor")
graph.add_edge("editor","scriptwriter")
graph.add_edge("scriptwriter","translator")
graph.add_edge("translator",END)
```

> **Three nodes, one State.** The arrows set the order: editor, then scriptwriter, then translator. Each node reads keys from the State and writes its own key back. `START` and `END` only mark where the graph begins and stops.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).
