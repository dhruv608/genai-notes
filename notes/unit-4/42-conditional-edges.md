# Conditional Edges

> Unit 4 · Workflows with LangGraph · Lesson 6  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/conditional-edges/)

## 1. What Is a Conditional Edge?

> **Definition.** A **conditional edge** lets the graph **choose the next node** by reading the **state**. A normal edge always goes to the same node. This is also called **routing**: the graph routes each input to the right node.

> **A normal edge is fixed. A conditional edge decides.** After Step A, a small function looks at the state and says which node runs next.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## 2. Our Example: A Student Question Router

Students ask very different things, and each kind needs its own helper. We build a router that sends each question to the right one.

> **Only one branch runs.** The router reads the question and picks a label. The conditional edge sends the question to that branch, and the other two never start.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## 3. How Does It Work?

In our example, after the router finishes, the graph must pick academics, hostel or chitchat. We tell it with one line:

```text
graph.add_conditional_edges(
    "router",                              # after this node finishes...
    pick_branch,                           # ...run this function to choose
    ["academics", "hostel", "chitchat"],   # it may pick any of these nodes
)
```

> **pick_branch only reads the label and returns it.** The router already made the decision.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## 4. Build It: State and Router

First the State and the router node.

```text
class RouterState(TypedDict):
    question: str
    route: str
    answer: str

class Route(BaseModel):
    route: Literal["academics", "hostel", "chitchat"]

router_model = model.with_structured_output(Route)
```

```text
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

> **Why one label?** The conditional edge needs an exact node name. A free answer such as "I think this is about hostels" would break the next step.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## 5. Build It: Branches and the Conditional Edge

Then the three branches, and the conditional edge that connects them. Here each branch is the same model with a different role. In real apps each branch has its own data or tools, and the next lessons add that.

```text
def academics_node(state: RouterState):
    reply = model.invoke(f"You are an academic advisor. Answer in 2 sentences.\n\n{state['question']}")
    return {"answer": reply.content.strip()}

def hostel_node(state: RouterState):
    reply = model.invoke(f"You are a hostel warden. Answer in 2 sentences.\n\n{state['question']}")
    return {"answer": reply.content.strip()}

def chitchat_node(state: RouterState):
    reply = model.invoke(f"Reply in one friendly sentence.\n\n{state['question']}")
    return {"answer": reply.content.strip()}
```

```text
def pick_branch(state: RouterState) -> str:
    return state["route"]

graph = StateGraph(RouterState)
graph.add_node("router", router_node)
graph.add_node("academics", academics_node)
graph.add_node("hostel", hostel_node)
graph.add_node("chitchat", chitchat_node)

graph.add_edge(START, "router")
graph.add_conditional_edges("router", pick_branch, ["academics", "hostel", "chitchat"])
graph.add_edge("academics", END)
graph.add_edge("hostel", END)
graph.add_edge("chitchat", END)
app = graph.compile()
```

> **The list ["academics", "hostel", "chitchat"]** names every node the function may return. LangGraph needs it to draw and check the graph.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## 6. Run It and Read the Result

We invoke the graph with three questions.

```text
for question in ["How is CGPA calculated?", "What time does the mess open?", "Hello, how are you?"]:
    result = app.invoke({"question": question})
    print(f"Q: {question}")
    print(f"route: {result['route']}")
    print(f"A: {result['answer']}\n")
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

## 7. Other Ways to Build a Router

The router in our example is a model. It does not have to be. The conditional edge only needs a function that returns the next node name.

> **Rule of thumb:** if the rule is obvious (a score, a count), use Python. If meaning matters (the topic of a question), use a model.

> **Agents route differently.** The model asks for a tool, and the graph checks whether it did. You will see this in the Agents lesson.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).

LangGraph docs

[Graph API: conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api)

[Workflows and agents: routing](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-edges/).
