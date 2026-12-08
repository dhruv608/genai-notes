# Sequential Workflow

> Unit 4 · Workflows with LangGraph · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/sequential-workflow/)

## 1. What Is a Sequential Workflow?

> **Definition.** A **sequential workflow** is a graph whose nodes run **one after another** in a **fixed order**. Each node reads what the node before it wrote.

> **Each step reads the result of the step before it.** Step B cannot start until A is done, and C needs B. That fixed order is what makes it sequential.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 2. Why Split the Work?

Take one task: turn a rough Hinglish note into an English video script. One big prompt can try to do it all, but small steps work better. In the LangGraph docs, this shape is called **prompt chaining**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 3. Our Example: Rough Hinglish Note to an English Script

Here is what we will build.

> **We give it a rough Hinglish note and get back an English video script.** Three small jobs sit in between, and each one uses the result of the one before it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 4. Build It: State and One Node

First the State, then one node. The other two nodes follow the same pattern.

```text
from typing import TypedDict

class State(TypedDict):
    raw_input: str
    edited_text: str
    script_text: str
    final_output: str
```

```text
def editor_node(state: State):
    prompt = ChatPromptTemplate.from_template("""
You are an expert copyeditor.
Fix the grammar and spelling of the Hinglish text below. Keep it in Hinglish, do not translate.
Keep the meaning and the tone.
Return only the edited text.

Text:
{text}
""")
    chain = prompt | model | StrOutputParser()
    text = chain.invoke({"text": state["raw_input"]})
    return {"edited_text": text}
```

> **The scriptwriter and the translator look the same.** Only the prompt text, the key they read and the key they write are different.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 5. Build It: Connect the Nodes

You know the parts from the LangGraph Fundamentals lesson: state, nodes and edges. Now we add the nodes, set the order with edges, and compile.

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

## 6. Run It and Read the Result

We invoke the graph with only the raw text.

```text
app = graph.compile()
result = app.invoke({
    "raw_input" :"subha jldi uthke walk pe jao, mind fresh rehta hai aur body bhi strong. pani khub piyo, ghar ka khana kao aur 8 ghnte soo, healty rehna hai to bas itna kaafi hai"
})

print(result['final_output'])
```

> **Use it when the steps always run in the same order.** If a step may need a retry, or the path depends on the result, use a loop or a conditional edge instead.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/sequential-workflow/).
