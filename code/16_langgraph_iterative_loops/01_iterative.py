from dotenv import load_dotenv
load_dotenv()


from langchain.chat_models import init_chat_model
from typing import TypedDict
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser , PydanticOutputParser
from pydantic import BaseModel , Field
from langgraph.graph import StateGraph , END , START
writter_llm = init_chat_model("mistralai:open-mistral-nemo" ,temperature=0.7)
reviewer_llm = init_chat_model("mistralai:open-mistral-nemo",temperature=0.3)
from rich import print

parser = StrOutputParser()
class State(TypedDict):
    topic:str
    draft:str
    reviewer_feedback:str
    is_approved:bool
    attempt:int

WRITER_SYSTEM_PROMPT = """You are an expert LinkedIn copywriter known for writing authentic, high-engagement posts.
Your goal is to write a publish-ready LinkedIn post based on the given topic.
Editorial Rules:
1. Strong, attention-grabbing hook in the very first line (no cheesy clichés).
2. Format: Easy to skim with short 1-2 sentence paragraphs and bullet points where helpful.
3. Length: Approximately 150 to 200 words.
4. Tone: Insightful, professional, yet conversational and human.
5. Ending: Conclude with a thought-provoking question to encourage comments.
6. Strict constraint: DO NOT use any hashtags."""

writter_prompt = ChatPromptTemplate.from_messages([
    ("system",WRITER_SYSTEM_PROMPT),
    ("human","""
        Topic:{topic}
        If is not first draft 
        this is previous Draft {draft}
        this is feedback of this draft {feedback}
        Instructions: 
        - If this is the first draft (no feedback), write an amazing fresh post.
        - If feedback is provided, carefully rewrite the draft to address EVERY critique while keeping the core message intact. 
    """)])


def writer_node(state:State)->dict:
    """Write the post on give topic and also improve if any feedback is there?"""
    attempt = state.get("attempt",0) +1
    chain = writter_prompt | writter_llm | parser
    response =  chain.invoke({
                        "topic":state["topic"],
                        "draft":state["draft"] ,
                        "feedback":state["reviewer_feedback"]})

    return {"draft":response,"attempt":attempt}


REVIEWER_SYSTEM_PROMPT = """You are a strict, world-class LinkedIn editor. You evaluate drafts with high standards.

Check against these 5 criteria:
1. Is the first line a strong hook?
2. Is it easy to skim (short paragraphs)?
3. Is it around 150-200 words?
4. Does it end with an engaging question?
5. Are there ZERO hashtags?

Approve only if all 5 criteria are met. Keep feedback to 1 or 2 concise sentences explaining what needs improvement or why it was approved."""

reviewer_prompt = ChatPromptTemplate.from_messages([
    ("system", REVIEWER_SYSTEM_PROMPT),
    ("human", "Evaluate this draft:\n\n{draft} of this {topic}")
])

class ReviewerFeedBack(BaseModel):
    is_approved : bool = Field(description="Weather Draft is approved or not")
    feedback:str=Field(description="Feedback of draft to improve")

# with_structured_output uses the provider's native JSON mode -> always returns a ReviewerFeedBack object
structured_reviewer = reviewer_llm.with_structured_output(ReviewerFeedBack)

def reviewer_node(state:State)->dict:
    draft = state["draft"]
    topic = state["topic"]
    chain = reviewer_prompt | structured_reviewer
    response = chain.invoke({"draft":draft,"topic":topic})

    return {"reviewer_feedback":response.feedback,"is_approved":response.is_approved }


"""Loop: reviewer -> back to writer until approved or 3 attempts"""
def quality_gate(state:State):
    if state["is_approved"]:
        return END
    elif state["attempt"] >=3:
        return END
    else:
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

    



