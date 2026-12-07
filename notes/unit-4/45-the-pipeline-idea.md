# The Pipeline Idea

> Unit 4 · Agents with LangGraph · Lesson 9  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/the-pipeline-idea/)

## The Problem: One Big Prompt Does Too Much

We want to turn a rough text into a Hinglish video script. In the LangGraph docs, this shape is called **prompt chaining**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-pipeline-idea/).

## The Idea: An Assembly Line

> **Definition.** A **sequential workflow** is a graph whose nodes run one after another in a fixed order. Each node reads what the one before it wrote, and writes its own result into the state.

| Node | Its job | Reads | Writes |
|---|---|---|---|
| `editor` | fix grammar and spelling, smooth the flow | `raw_input` | `edited_text` |
| `scriptwriter` | turn the clean text into a catchy video script | `edited_text` | `script_text` |
| `translator` | turn the script into natural Hinglish | `script_text` | `final_output` |

> **Nothing is passed by hand.** Each node reads a key that an earlier node wrote. The state carries the work from step to step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-pipeline-idea/).

## The Three Nodes

Each node has one job and its own role in the prompt.

```text
def scriptwriter_node(state:pipelinestate):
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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-pipeline-idea/).
