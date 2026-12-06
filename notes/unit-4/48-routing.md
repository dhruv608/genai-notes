# Routing

> Unit 4 · Agents with LangGraph · Lesson 12  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/routing/)

## The Problem: One Prompt for Every Question

Students ask very different things. A hostel question and a CGPA question need different helpers. In the LangGraph docs, this shape is called **routing**.

> **One prompt cannot be all three helpers.** Each kind of question needs its own prompt. So first we **find the kind**, then we run only that branch.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/routing/).

## The Idea: A Router

> **Definition.** **Routing** means one step reads the input and picks which branch runs next. Only that branch runs.

| State key | Who writes it | What it holds |
|---|---|---|
| `question` | we, at the start | what the student asked |
| `route` | router | `academics`, `hostel` or `chitchat` |
| `answer` | the branch that ran | the final reply |

> **Only one branch runs.** The other two never start, so we pay for one model call in the branch, plus one for the router.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/routing/).

## The Router: Ask for One Label

The router is a node that asks the model for one word.

```text
class Route(BaseModel):
    route: Literal["academics", "hostel", "chitchat"]
router_model = model.with_structured_output(Route)

def router_node(state: RouterState):
    """Read the question and pick a branch"""
    decision = router_model.invoke(
        "Classify this student question. "
        "academics = courses, grades, credits, CGPA. "
        "hostel = hostel, mess, rooms, fees. "
        "chitchat = greetings and small talk.\n\n"
        f"Question: {state['question']}"
    )
    return {"route": decision.route}
```

> **We ask for one label, not a sentence.** `with_structured_output(Route)` forces the model to answer with one of the three words. A free text answer like “I think this is about hostels” would break the next step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/routing/).

## Conditional Edges: Follow the Label

A small function turns the label into the next node.

| Part | What it does |
|---|---|
| `pick_branch` | reads `route` from the state and returns the **name of the next node** |
| `add_conditional_edges` | after `router`, call `pick_branch` and go where it says |
| the list `[…]` | every node it may return. LangGraph needs it to draw and check the graph |

```text
def pick_branch(state: RouterState) -> str:
    return state["route"]

graph.add_conditional_edges("router", pick_branch, ["academics", "hostel", "chitchat"])
```

> **A normal edge always goes to the same place. A conditional edge asks a function.** That function is the whole idea of routing.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/routing/).

## Run It: Three Questions

We send three questions through the graph.

| Question | Route the router chose |
|---|---|
| How is CGPA calculated? | `academics` |
| What time does the mess open? | `hostel` |
| Hello, how are you? | `chitchat` |

> **All three went to the right branch** in a real run. The router decides the branch. The text of each answer is then written by the model, so it can change on every run.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/routing/).

LangGraph docs

[Workflows and agents: routing](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API: conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/routing/).
