from dotenv import load_dotenv
load_dotenv()


from langchain.chat_models import init_chat_model
from typing import TypedDict
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pydantic import BaseModel , Field
from langgraph.graph import StateGraph , END , START

writer_llm = init_chat_model("groq:openai/gpt-oss-20b" ,temperature=0.7)
reviewer_llm = init_chat_model("groq:openai/gpt-oss-20b",temperature=0.3)

parser = StrOutputParser()

class State(TypedDict):
    topic:str
    draft:str
    reviewer_feedback:str
    is_approved:bool
    attempt:int


writer_prompt = ChatPromptTemplate.from_messages([
    ("system","You are a LinkedIn copywriter. Write a post of about 150 words with a strong first line and a question at the end. No hashtags."),
    ("human","""Topic: {topic}
Previous draft: {draft}
Feedback: {feedback}

If there is no feedback, write a fresh post. Otherwise rewrite the draft to fix the feedback.""")
])


def writer_node(state:State)->dict:
    """Write the post, or rewrite it if there is feedback"""
    attempt = state.get("attempt",0) +1
    chain = writer_prompt | writer_llm | parser
    response =  chain.invoke({
                        "topic":state["topic"],
                        "draft":state["draft"] ,
                        "feedback":state["reviewer_feedback"]})

    return {"draft":response,"attempt":attempt}


reviewer_prompt = ChatPromptTemplate.from_messages([
    ("system","You are a strict LinkedIn editor. Approve only if the post has a strong first line, short paragraphs, about 150 words, a question at the end and no hashtags. Keep the feedback to 1 or 2 sentences."),
    ("human","Topic: {topic}\n\nDraft:\n{draft}")
])

class ReviewerFeedback(BaseModel):
    is_approved : bool = Field(description="Whether the draft is approved or not")
    feedback:str=Field(description="Feedback of draft to improve")

structured_reviewer = reviewer_llm.with_structured_output(ReviewerFeedback)

def reviewer_node(state:State)->dict:
    chain = reviewer_prompt | structured_reviewer
    response = chain.invoke({"draft":state["draft"],"topic":state["topic"]})

    return {"reviewer_feedback":response.feedback,"is_approved":response.is_approved }


"""Loop: reviewer -> back to writer until approved or 3 attempts"""
def quality_gate(state:State):
    if state["is_approved"] or state["attempt"] >= 3:
        return END
    return "writer"


graph = StateGraph(State)

graph.add_node("writer",writer_node)
graph.add_node("reviewer",reviewer_node)

graph.add_edge(START , "writer")
graph.add_edge("writer","reviewer")
graph.add_conditional_edges("reviewer",quality_gate)

app = graph.compile()

topic = input("\nWhat topic do you want a LinkedIn post about?\n> ").strip()

initial_state = {
        "topic": topic,
        "draft": "",
        "reviewer_feedback": "",
        "is_approved": False,
        "attempt": 0,
}

res = app.invoke(initial_state)

print(res)
