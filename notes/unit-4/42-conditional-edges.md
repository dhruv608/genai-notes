# Conditional Edges

> Unit 4 · Agents with LangGraph · Lesson 7  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/conditional-edges/)

## The Problem: Not Every Path Is Straight

Sometimes the next step depends on what happened.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## Conditional Edges: A Router Function

A normal edge always goes to the same place. A conditional edge asks a function where to go.

```text
def quality_gate(state:State):
    if state["is_approved"]:
        return END
    elif state["attempt"] >=3:
        return END
    else:
        return "writer"

graph.add_conditional_edges("reviewer",quality_gate)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## One Source, Many Paths

The same call can choose between more than two paths.

```text
def route_query(state:State) -> str:
    """Traffic officer: routes to academic_rag, fee_rag, or general."""
    if state["query_type"] == "academic":
        return "academic_rag"
    elif state["query_type"] == "fee":
        return "fee_rag"
    else:
        return "general"

workflow.add_conditional_edges("classifier", route_query)
workflow.add_edge("academic_rag", "response")
workflow.add_edge("fee_rag", "response")
workflow.add_edge("general", "response")
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## Quick Revision

The whole lesson on one page.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

LangGraph docs

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
