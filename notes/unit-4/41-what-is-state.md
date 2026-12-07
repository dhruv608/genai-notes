# What Is State?

> Unit 4 · Agents with LangGraph · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/what-is-state/)

## The Problem: Steps Need to Share Data

Our graph has many steps. A step in the middle often needs something that an earlier step made.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-state/).

## What Is State?

> **Definition.** The **state** is the shared data of the graph. It is a dictionary with fixed keys. Every step can read all of it, and every step can write to it.

Your sequential graph has four keys. Watch them fill up, step by step.

| When | raw_input | edited_text | script_text | final_output |
|---|---|---|---|---|
| **Start** | **your text** | – | – | – |
| **After the editor** | your text | **clean text** | – | – |
| **After the scriptwriter** | your text | clean text | **video script** | – |
| **After the translator** | your text | clean text | video script | **Hinglish text** |

```text
class pipelinestate(TypedDict):
    raw_input : str
    edited_text : str
    script_text :str
    final_output:str
```

> **You start the graph with only one key.** In your code: `app.invoke({"raw_input": "..."})`. The other keys stay empty until a node fills them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-state/).

## A Node Returns Only What It Changes

A node is a normal Python function. It receives the **whole** state, but it returns only the keys it wants to change.

```text
def editor_node(state:pipelinestate):
    # ... build the prompt and call the model ...
    return {"edited_text":response.content.strip()}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-state/).
