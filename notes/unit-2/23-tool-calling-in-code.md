# Tool Calling in Code

> Unit 2 · Build with LangChain · Lesson 16  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/tool-calling-in-code/)

## 1. Make a Tool

Put `@tool` above a normal function. The docstring tells the LLM when to use it, and the type hints tell it what to send.

| The tool has | It comes from |
|---|---|
| `.name` | the function name, like `multiply` |
| `.description` | the docstring |
| `.args` | the type hints, `a: int, b: int` |
| `.invoke({...})` | the way to run it: the arguments go in a dictionary |

```text
from langchain_core.tools import tool

@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together."""
    return a * b
```

> **What does @tool do?** It turns a normal function into a **tool object**. Your code inside the function does not change. LangChain wraps it and fills in the rest from your function.

> **If you print a tool,** you see `name`, `description`, `args_schema` and `func`. The `args_schema` holds the arguments. `.args` is made from it. `func` is your own function, kept inside the tool.

> **It is not a plain function any more.** `multiply(45, 12)` gives an error. Run it with `multiply.invoke({'a': 45, 'b': 12})`, and you get `540`.

> **Why does this matter?** The model needs a name, a description and the arguments to choose a tool. `@tool` makes all three for you.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/tool-calling-in-code/).

## 2. Attach the Tools: bind_tools

The model has to know which tools you have. You give them with `bind_tools`. After that, the model can ask for any of them.

```mermaid
flowchart LR
  Q(["Question"]) --> M1["Model<br/>asks for a tool"] --> T["We run<br/>the tool"] --> M2["Model<br/>reads the result"] --> A(["Final answer"])
  class Q,A term
  class M1,M2 step
  class T fn
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
```

## 3. One Tool: Call It Directly

The LLM answers with a tool call: the tool name and the arguments. If you have **one** tool, you do not need to look anything up. Call the tool yourself with those arguments.

```text
tool_call = ai_message.tool_calls[0]
tool_output = multiply.invoke(tool_call["args"])
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/tool-calling-in-code/).

## 4. Many Tools: A Dictionary

With many tools, the LLM can ask for any of them, and it only sends the **name** as a string. So we keep our tools in a **dictionary**: the name is the key, the tool is the value.

```text
tools_by_name = {}
for t in tools:
    tools_by_name[t.name] = t
```

```text
tools_by_name = {t.name: t for t in tools}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/tool-calling-in-code/).

## 5. Many Tools: Find the Tool by Name

We use the name the LLM sent to find the tool in the dictionary, then run it. The LLM can ask for more than one tool call in one answer, so we loop over them.

```text
tools_by_name = {t.name: t for t in tools}

for tool_call in ai_message.tool_calls:
    tool_name = tool_call["name"]
    selected_tool = tools_by_name[tool_name]
    argument = tool_call["args"]
    tool_output = selected_tool.invoke(argument)

    messages.append(ToolMessage(
        content=str(tool_output),
        tool_call_id=tool_call["id"]
    ))
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/tool-calling-in-code/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/tool-calling-in-code/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/tool-calling-in-code/).
