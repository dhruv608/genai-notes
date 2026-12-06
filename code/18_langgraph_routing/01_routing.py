from dotenv import load_dotenv
load_dotenv()

from typing import TypedDict, Literal
from pydantic import BaseModel
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph, START, END

model = init_chat_model("groq:openai/gpt-oss-20b")

"""State: the question, the route the router picks, and the final answer"""
class RouterState(TypedDict):
    question: str
    route: str
    answer: str

"""The router asks the LLM for ONE label. Structured output keeps the label clean"""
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

"""Three branches. Each one has its own prompt"""
def academics_node(state: RouterState):
    reply = model.invoke(f"You are an academic advisor. Answer in 2 sentences.\n\n{state['question']}")
    return {"answer": reply.content.strip()}

def hostel_node(state: RouterState):
    reply = model.invoke(f"You are a hostel warden. Answer in 2 sentences.\n\n{state['question']}")
    return {"answer": reply.content.strip()}

def chitchat_node(state: RouterState):
    reply = model.invoke(f"Reply in one friendly sentence.\n\n{state['question']}")
    return {"answer": reply.content.strip()}

"""The routing function: returns the NAME of the next node"""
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

for question in ["How is CGPA calculated?", "What time does the mess open?", "Hello, how are you?"]:
    result = app.invoke({"question": question})
    print(f"Q: {question}")
    print(f"route: {result['route']}")
    print(f"A: {result['answer']}\n")
