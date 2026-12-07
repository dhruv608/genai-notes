import operator
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END


class Overwrite(TypedDict):
    notes: list


class Merge(TypedDict):
    notes: Annotated[list, operator.add]


def first(state):
    return {"notes": ["from first"]}


def second(state):
    return {"notes": ["from second"]}


def run(State):
    graph = StateGraph(State)
    graph.add_node("first", first)
    graph.add_node("second", second)
    graph.add_edge(START, "first")
    graph.add_edge("first", "second")
    graph.add_edge("second", END)
    return graph.compile().invoke({"notes": []})


print("overwrite:", run(Overwrite))
print("merge:    ", run(Merge))
