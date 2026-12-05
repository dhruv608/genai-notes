from dotenv import load_dotenv

load_dotenv()

from typing import TypedDict
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt , Command

load_dotenv()

model = init_chat_model("mistralai:open-mistral-nemo", temperature=0.7)

parser = StrOutputParser()


class State(TypedDict):
    topic:str
    draft:str
    human_feedback:str
    is_approved:bool

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert LinkedIn copywriter. Write a high-engagement post.
Rules: Strong hook in line 1, short paragraphs, under 150 words, ends with a question, no hashtags."""),
    ("human", """Topic: {topic}
Previous Draft: {draft}
Human Feedback to incorporate: {feedback}
If no feedback is provided, write a great initial post. 
If human feedback is provided, revise the draft precisely as requested by the human!""")
])

def writer_node(state:State)->dict:
    chain = writer_prompt | model | parser
    new_draft = chain.invoke({
        "topic":state["topic"],
        "draft":state["draft"],
        "feedback":state["human_feedback"]
    })
    return {"draft":new_draft}

"""interrupt() pauses the graph here and waits for a human"""
def human_node(state:State)->dict:
    human_input= interrupt({
        "message":"please review the draft below",
        "draft":state["draft"]
    })
    is_approved=human_input.strip().lower() in ["approve","approved","yes","y","ok"]

    return {
        "human_feedback":human_input,
        "is_approved":is_approved
    }



def human_decision_gate(state:State)->str:
    if state["is_approved"]:
        return END
    else:
        print(f"\n Human requested changes: '{state['human_feedback']}'. Sending back to AI Writer...")
        return "writer"

workflow = StateGraph(State)

workflow.add_node("writer",writer_node)
workflow.add_node("human_review",human_node)


workflow.add_edge(START,"writer")
workflow.add_edge("writer","human_review")
workflow.add_conditional_edges("human_review",human_decision_gate)

memory = MemorySaver()
app = workflow.compile(checkpointer=memory)


topic = input("\nEnter LinkedIn Topic: ").strip()
config= {"configurable":{"thread_id":"session_001"}}

    # Step 1: Initial Run (Runs writer -> pauses at human_review)
initial_state = {
        "topic": topic,
        "draft": "",
        "human_feedback": "",
        "is_approved": False
    }

result = app.invoke(initial_state , config=config)

"""Command(resume=...) sends the human answer back and the graph continues"""
while True:
    state_snapshot = app.get_state(config)

    if not state_snapshot.next:
        break;
    current_draft = state_snapshot.values.get("draft")
    print(f"[AI GENERATED DRAFT]:\n\n{current_draft}")

    feedback = input("\nType 'approve' to publish, OR type your feedback/changes:\n> ").strip()
    result = app.invoke(Command(resume=feedback),config=config)
    