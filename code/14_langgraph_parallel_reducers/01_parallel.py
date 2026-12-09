from typing import TypedDict
from pydantic import BaseModel , Field
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph , END , START
from langchain_core.prompts import ChatPromptTemplate
from rich import print

model = init_chat_model("groq:openai/gpt-oss-20b")



"""State: one key per check, so the parallel nodes never write the same key"""
class ResumeState(TypedDict):
    resume_text : str
    skills_score : int
    experience_score : int
    clarity_score : int


"""Score: the shape of one model answer, a number and not a sentence"""
class Score(BaseModel):
    score : int = Field(description="A whole number from 1 to 10")


def skills_node(state :ResumeState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Read the following resume and judge how strong and relevant the technical skills are.
Give a score from 1 to 10, where 1 means weak and 10 means excellent.

Resume:
{resume_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"resume_text":state["resume_text"]})
    return {"skills_score":result.score}

def experience_node(state :ResumeState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Read the following resume and judge the projects, internships and work experience.
Give a score from 1 to 10, where 1 means no real experience and 10 means excellent.

Resume:
{resume_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"resume_text":state["resume_text"]})
    return {"experience_score":result.score}

def clarity_node(state :ResumeState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Read the following resume and judge how clear, short and well written it is.
Give a score from 1 to 10, where 1 means confusing and vague and 10 means very clear.

Resume:
{resume_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"resume_text":state["resume_text"]})
    return {"clarity_score":result.score}


builder = StateGraph(ResumeState)


builder.add_node("skills_node",skills_node)
builder.add_node("experience_node",experience_node)
builder.add_node("clarity_node",clarity_node)


"""Parallel: START goes to all 3 nodes, they run at the same time"""
builder.add_edge(START ,"skills_node")
builder.add_edge(START ,"experience_node")
builder.add_edge(START ,"clarity_node")


builder.add_edge("skills_node",END)
builder.add_edge("experience_node",END)
builder.add_edge("clarity_node",END)

app = builder.compile()

sample_resume = """
    Riya Sharma. BCA student.
    Skills: Python, SQL, basic LangChain.
    Built a college chatbot with RAG.
    2 month internship.
    I am hard working and good in many things, looking for a job where I can grow.
    """

res = app.invoke({"resume_text":sample_resume})
print("skills_score:", res["skills_score"])
print("experience_score:", res["experience_score"])
print("clarity_score:", res["clarity_score"])
