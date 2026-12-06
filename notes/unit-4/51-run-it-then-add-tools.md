# Run It, Then Add Tools

> Unit 4 · Agents with LangGraph · Lesson 15  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/run-it-then-add-tools/)

## Run It: Watch the Attempts

We start with a topic, an empty draft and attempt 0.

```text
graph = StateGraph(State)

graph.add_node("writer",writer_node)
graph.add_node("reviewer",reviewer_node)

graph.add_edge(START , "writer")

graph.add_edge("writer","reviewer")

graph.add_conditional_edges("reviewer",quality_gate)

app = graph.compile()

initial_state = {
        "topic": topic,
        "draft": "",
        "reviewer_feedback": "",
        "is_approved": False,
        "attempt": 0,
}

res = app.invoke(initial_state)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/run-it-then-add-tools/).

## Add Tools: The Writer Can Search

Some topics need fresh facts. We give the writer a search tool.

```text
search_tool = TavilySearch(max_results = 3)
tools = [search_tool]
writter_llm_with_tools = writter_llm.bind_tools(tools)
tool_node = ToolNode(tools)

def should_use_tool(state:State):
    last_message = state['messages'][-1]

    if getattr(last_message,'tool_calls',None):
        return "tools"
    return "extract_draft"
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/run-it-then-add-tools/).

## Two Loops in One Graph

The new graph has a tool loop inside the review loop.

| Loop | Goes between | It stops when… |
|---|---|---|
| **Tool loop** (inside) | writer and tools | the writer asks for no more tools: `should_use_tool` returns `"extract_draft"` |
| **Review loop** (outside) | reviewer and writer | approved, or 3 attempts: `should_stop_looping` returns `END` |

```text
graph = StateGraph(State)

graph.add_node("writer",writer_node)
graph.add_node("tools",tool_node)
graph.add_node("extract_draft",extract_draft_node)
graph.add_node("reviewer",reviewer_node)

graph.add_edge(START ,"writer")

graph.add_conditional_edges("writer",should_use_tool)

# ReAct loop: tool results go back to the writer, which then writes the post (or searches again)
graph.add_edge("tools","writer")

graph.add_edge("extract_draft","reviewer")

graph.add_conditional_edges("reviewer",should_stop_looping)
```

> **This graph is an agent.** The model decides by itself whether to use a tool, and a loop keeps running until the job is done. It is the ReAct loop from the Tool Calling lesson, now inside a graph with a reviewer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/run-it-then-add-tools/).

## Quick Revision

The whole lesson on one page.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/run-it-then-add-tools/).

LangGraph docs

[Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/run-it-then-add-tools/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/run-it-then-add-tools/).
