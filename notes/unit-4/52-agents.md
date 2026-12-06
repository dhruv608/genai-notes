# Agents

> Unit 4 · Agents with LangGraph · Lesson 16  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/agents/)

## The Problem: Which Tool, and How Many Times?

A student asks for a CGPA and for the credits a B.Tech needs. We cannot know in advance which tools the model must use. In the LangGraph docs, this is called an **agent**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).

## The Idea: A Loop with Tools

> **Definition.** An **agent** is a model that can call tools in a loop. It stops when it answers without asking for a tool.

> **An agent is a loop.** The model calls a tool, reads the result, and thinks again. It stops when it answers without asking for a tool. The edge that decides is `tools_condition`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).

## Tools: Functions with a Docstring

A tool is a normal Python function. The model learns what it does from its docstring.

| Part | What it does |
|---|---|
| `@tool` | turns a normal Python function into a tool the model can call |
| the docstring | the model reads it to decide **when** to use the tool. Write it clearly |
| the type hints | tell the model what arguments to send |
| `bind_tools` | shows the list of tools to the model |

```text
@tool
def calculate_cgpa(grade_points: list[float], credits: list[float]) -> float:
    """Calculate CGPA from the grade point and the credits of each course."""
    total = sum(g * c for g, c in zip(grade_points, credits))
    return round(total / sum(credits), 2)

@tool
def calculate_cgpa(grade_points: list[float], credits: list[float]) -> float:
    """Calculate CGPA from the grade point and the credits of each course."""
    total = sum(g * c for g, c in zip(grade_points, credits))
    return round(total / sum(credits), 2)

@tool
def credits_needed(programme: str) -> str:
    """Total credits needed to graduate. programme is 'B.Tech' or 'B.Des'."""
    table = {"b.tech": "142-155 credits", "b.des": "143 credits"}
    return table.get(programme.lower(), "unknown programme")

tools = [calculate_cgpa, credits_needed]
model_with_tools = model.bind_tools(tools)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).

## The Graph: Three Small Parts

One model node, one tool node, and the edges that make the loop.

| Part | What it does |
|---|---|
| `MessagesState` | a ready state with one key, `messages`. New messages are added to the list |
| `ToolNode(tools)` | runs the tool the model asked for and adds the result as a message |
| `tools_condition` | if the last message asks for a tool, go to `tools`. If not, go to `END` |
| `add_edge("tools", "llm_call")` | after a tool runs, always go back to the model. This edge makes the loop |

```text
def llm_call(state: MessagesState):
    """The LLM reads all messages and either answers or asks for a tool"""
    return {"messages": [model_with_tools.invoke(state["messages"])]}

graph = StateGraph(MessagesState)
graph.add_node("llm_call", llm_call)
graph.add_node("tools", ToolNode(tools))

graph.add_edge(START, "llm_call")
"""tools_condition: if the LLM asked for a tool, go to 'tools'. If not, go to END"""
graph.add_conditional_edges("llm_call", tools_condition)
graph.add_edge("tools", "llm_call")

app = graph.compile()
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).

## A Real Run: Five Steps

We asked for a CGPA and the credits a B.Tech needs.

| Step | Node | What happened |
|---|---|---|
| 1 | `llm_call` | asked for `calculate_cgpa` with grade points 9, 8, 10 and credits 4, 3, 2 |
| 2 | `tools` | ran it and returned `8.89` |
| 3 | `llm_call` | asked for `credits_needed` with programme “B.Tech” |
| 4 | `tools` | returned `142-155 credits` |
| 5 | `llm_call` | no tool needed. It wrote the final answer, and the graph went to `END` |

> **Check the maths:** (9×4 + 8×3 + 10×2) ÷ 9 = 80 ÷ 9 = 8.89. The model did not do the sum. The tool did, so the number is exact.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).

## Agent or Workflow?

An agent is not always better.

|  | Workflow | Agent |
|---|---|---|
| Who picks the next step | we do, when we build the graph | the model does, while it runs |
| Steps and cost | known and fixed | can change on every run |
| Good for | jobs with clear steps | open jobs where the path is not known |

> **Start with a workflow.** Use an agent only when the steps cannot be known in advance. Agents are more flexible, and also harder to predict and to test.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).

LangGraph docs

[Workflows and agents: agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Overview](https://docs.langchain.com/oss/python/langgraph/overview)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/agents/).
