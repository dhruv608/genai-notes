from dotenv import load_dotenv
load_dotenv()

import operator
from typing import TypedDict, Annotated
from pydantic import BaseModel
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

model = init_chat_model("groq:openai/gpt-oss-20b")

"""State: the topic, the planned sections, the written sections, the final guide.
completed_sections has a reducer (operator.add), so every worker ADDS to the list"""
class GuideState(TypedDict):
    topic: str
    sections: list[str]
    completed_sections: Annotated[list[str], operator.add]
    final_guide: str

"""The orchestrator asks the LLM for a plan: a list of section titles"""
class Plan(BaseModel):
    sections: list[str]

planner = model.with_structured_output(Plan)

def orchestrator_node(state: GuideState):
    """Split the topic into 3 sections"""
    plan = planner.invoke(f"Plan a short guide on: {state['topic']}. Give exactly 3 section titles.")
    return {"sections": plan.sections}

"""A worker writes ONE section. It gets its own small state, not the whole graph state"""
class WorkerState(TypedDict):
    section: str
    topic: str

def worker_node(state: WorkerState):
    reply = model.invoke(
        f"Write 2 sentences for the section '{state['section']}' of a guide on {state['topic']}."
    )
    return {"completed_sections": [f"## {state['section']}\n{reply.content.strip()}"]}

"""Send creates one worker for each section. How many workers? Only the plan decides"""
def assign_workers(state: GuideState):
    return [Send("worker", {"section": s, "topic": state["topic"]}) for s in state["sections"]]

def synthesizer_node(state: GuideState):
    """Join all the written sections into one guide"""
    return {"final_guide": "\n\n".join(state["completed_sections"])}

graph = StateGraph(GuideState)
graph.add_node("orchestrator", orchestrator_node)
graph.add_node("worker", worker_node)
graph.add_node("synthesizer", synthesizer_node)

graph.add_edge(START, "orchestrator")
graph.add_conditional_edges("orchestrator", assign_workers, ["worker"])
graph.add_edge("worker", "synthesizer")
graph.add_edge("synthesizer", END)

app = graph.compile()

result = app.invoke({"topic": "How to prepare for a placement interview"})
print("Sections planned:", result["sections"])
print()
print(result["final_guide"])
