from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    name: str
    greeting: str
    loud: str


def greet(state: State):
    return {"greeting": "Hello " + state["name"]}


def shout(state: State):
    return {"loud": state["greeting"].upper() + "!"}


graph = StateGraph(State)

graph.add_node("greet", greet)
graph.add_node("shout", shout)

graph.add_edge(START, "greet")
graph.add_edge("greet", "shout")
graph.add_edge("shout", END)

app = graph.compile()

result = app.invoke({"name": "Dhruv"})
print(result)
