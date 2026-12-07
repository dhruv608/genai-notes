# Building a Graph

> Unit 4 · Workflows with LangGraph · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/building-a-graph/)

## The Problem: Someone Must Run the Steps in Order

We have a state and two functions. Who decides which one runs first?

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

## Node: A Function With a Name

A **node** is a normal Python function. It takes the state and returns the keys it changed. We add it to the graph with a name.

```text
def greet(state: State):
    return {"greeting": "Hello " + state["name"]}

def shout(state: State):
    return {"loud": state["greeting"].upper() + "!"}

graph = StateGraph(State)

graph.add_node("greet", greet)
graph.add_node("shout", shout)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

## Edge: An Arrow

> **Definition.** An **edge** is an arrow from one node to the next. **START** and **END** are two special names: the graph begins at START and stops at END.

```text
graph.add_edge(START, "greet")
graph.add_edge("greet", "shout")
graph.add_edge("shout", END)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

## compile and invoke: Run the Graph

The blueprint cannot run yet. We **compile** it, and then we **invoke** it.

```text
app = graph.compile()

result = app.invoke({"name": "Dhruv"})
print(result)
```

```text
{'name': 'Dhruv', 'greeting': 'Hello Dhruv', 'loud': 'HELLO DHRUV!'}
```

> **To see the graph:** print `app.get_graph().draw_mermaid()` and paste the text at mermaid.live. It draws the same picture as above.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/building-a-graph/).
