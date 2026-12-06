# Orchestrator-Worker

> Unit 4 · Agents with LangGraph · Lesson 13  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/orchestrator-worker/)

## The Problem: We Do Not Know How Many Parts

We want a short guide on a topic. How many sections it needs depends on the topic. In the LangGraph docs, this shape is called **orchestrator-worker**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/orchestrator-worker/).

## The Idea: Plan, Send, Join

> **Definition.** **Orchestrator-worker** means one step makes a plan, the graph starts one worker for each part of the plan, and a last step joins the results.

| Step | Job |
|---|---|
| **Orchestrator** | reads the topic and makes the plan: a list of section titles |
| **Workers** | one worker for each title. Each writes its own section, at the same time |
| **Synthesizer** | joins all the written sections into one guide |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/orchestrator-worker/).

## The Orchestrator: Make the Plan

The orchestrator asks the model for a list of section titles.

```text
class GuideState(TypedDict):
    topic: str
    sections: list[str]
    completed_sections: Annotated[list[str], operator.add]
    final_guide: str

class Plan(BaseModel):
    sections: list[str]
planner = model.with_structured_output(Plan)

def orchestrator_node(state: GuideState):
    """Split the topic into 3 sections"""
    plan = planner.invoke(f"Plan a short guide on: {state['topic']}. Give exactly 3 section titles.")
    return {"sections": plan.sections}
```

> **The reducer matters.** Many workers write to `completed_sections` at the same time. `Annotated[list[str], operator.add]` tells LangGraph to **add** each worker's list to the list, instead of overwriting it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/orchestrator-worker/).

## Send: One Worker for Each Section

`Send` starts a worker for each title, and all workers run together.

| Part | What it does |
|---|---|
| `Send("worker", {…})` | starts one worker, and gives it its own small input |
| the list comprehension | makes one `Send` for each section, so the number of workers is the number of sections |
| `WorkerState` | the worker sees only its `section` and the `topic`, not the whole state |

```text
class WorkerState(TypedDict):
    section: str
    topic: str

def worker_node(state: WorkerState):
    reply = model.invoke(
        f"Write 2 sentences for the section '{state['section']}' of a guide on {state['topic']}."
    )
    return {"completed_sections": [f"## {state['section']}\n{reply.content.strip()}"]}

def assign_workers(state: GuideState):
    return [Send("worker", {"section": s, "topic": state["topic"]}) for s in state["sections"]]

graph.add_conditional_edges("orchestrator", assign_workers, ["worker"])
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/orchestrator-worker/).

## Run It, and Compare

We send one topic through the graph.

| Topic we sent | Sections the orchestrator planned |
|---|---|
| How to prepare for a placement interview | Research the Company and Role Practice Common Interview Questions Polish Your Resume and Portfolio |

|  | Parallel (fan-out) | Orchestrator-worker |
|---|---|---|
| Number of branches | fixed when we build the graph | decided while the graph runs |
| What each branch does | a different job | the same job on a different part |
| Use it for | three different checks | a list of parts: sections, files, documents |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/orchestrator-worker/).

LangGraph docs

[Workflows and agents: orchestrator-worker](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API: Send](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/orchestrator-worker/).
