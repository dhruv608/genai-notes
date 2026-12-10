from dotenv import load_dotenv

load_dotenv()

from typing import TypedDict
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt , Command

model = init_chat_model("groq:openai/gpt-oss-20b", temperature=0.7)


class State(TypedDict):
    topic:str
    draft:str
    human_feedback:str
    is_approved:bool

writer_prompt = ChatPromptTemplate.from_template("""
You are a LinkedIn copywriter. Write a post under 150 words with a strong first line and a question at the end. No hashtags.

Topic: {topic}

Previous draft (empty on the first try): {draft}
Feedback from the person (empty on the first try): {human_feedback}

If the feedback is empty, write a new post on the topic.
If there is feedback, rewrite the previous draft and apply the feedback.
""")

"""A chain is a prompt, then a model, then a parser. We build it once"""
writer_chain = writer_prompt | model | StrOutputParser()

def writer_node(state:State)->dict:
    return {"draft":writer_chain.invoke(state)}

"""interrupt() pauses the graph here and waits for a human"""
def human_node(state:State)->dict:
    human_input = interrupt(state["draft"])
    return {
        "human_feedback":human_input,
        "is_approved":human_input.strip().lower() == "approve"
    }


def human_decision_gate(state:State)->str:
    if state["is_approved"]:
        return END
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
config = {"configurable":{"thread_id":"session_001"}}

initial_state = {"topic": topic, "draft": "", "human_feedback": "", "is_approved": False}

"""First run: the writer writes, then the graph pauses at human_review"""
res = app.invoke(initial_state , config=config)

"""Ask the person until they approve. Command(resume=...) sends the answer back"""
while not res["is_approved"]:
    print("[AI GENERATED DRAFT]:\n\n" + res["draft"])
    feedback = input("\nType 'approve' to publish, OR type your feedback/changes:\n> ").strip()
    res = app.invoke(Command(resume=feedback), config=config)

print("\nPublished:\n", res["draft"])
