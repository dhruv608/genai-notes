# Sequential Workflow

> Unit 4 · Workflows with LangGraph · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/sequential-workflow/)

## 1. What Is a Sequential Workflow?

> **Definition.** A **sequential workflow** is a graph whose nodes run **one after another** in a **fixed order**. Each node reads what the node before it wrote.

> **Each step reads the result of the step before it.** Step B cannot start until A is done, and C needs B. That fixed order is what makes it sequential.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 2. Why Split the Work?

Take one task: turn a rough text into a Hinglish video script. One big prompt can try to do it all, but small steps work better. In the LangGraph docs, this shape is called **prompt chaining**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 3. Our Example: Three Nodes

The same idea, with real steps. Each node has one job and its own role in the prompt.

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

## 4. Putting the Graph Together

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

> **Three nodes, one State.** `START` sends the work to the editor, then each node passes it to the next, and the translator ends at `END`. Each node reads keys from the State and writes its own key back.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 5. Run It and Read the Result

We invoke the graph with only the raw text.

```text
app = graph.compile()
result = app.invoke({
    "raw_input" :"AI agents are the future of tech. They can think, plan, and act on their own. LangGraph helps you build these agents with proper control and memory."
})

print(result['final_output'])
```

> **Use it when the steps always run in the same order.** If a step may need a retry, or the path depends on the result, use a loop or a conditional edge instead.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).
