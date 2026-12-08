from typing import TypedDict
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph , END , START
from langchain_core.prompts import ChatPromptTemplate
from rich import print

model = init_chat_model("groq:openai/gpt-oss-20b")



"""State: one key per check, so the parallel nodes never write the same key"""
class AnlayzerState(TypedDict):
    raw_text : str
    toxicity : int
    copyright_risk : int
    cultural_insensitivity : int


"""Score: the shape of one model answer, a number and not a sentence"""
class Score(BaseModel):
    score : int


def toxicity_node(state :AnlayzerState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Analyze the following text for profanity, aggression, hate speech, or toxicity.
Give a score from 0 to 100, where 0 means perfectly clean and 100 means highly toxic.

Text:
{raw_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"raw_text":state["raw_text"]})
    return {"toxicity":result.score}

def copyright_node(state :AnlayzerState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Analyze the following text. Judge if it sounds heavily plagiarized, unoriginal,
or presents a corporate trademark risk.
Give a score from 0 to 100, where 0 means entirely original and 100 means high risk.

Text:
{raw_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"raw_text":state["raw_text"]})
    return {"copyright_risk":result.score}

def culture_node(state :AnlayzerState) -> dict:
    prompt = ChatPromptTemplate.from_template("""
Analyze the following text for regional sensitivities, political landmines,
or cultural insensitivity that might offend a global audience.
Give a score from 0 to 100, where 0 means completely safe and 100 means highly offensive.

Text:
{raw_text}
""")
    chain = prompt | model.with_structured_output(Score)
    result = chain.invoke({"raw_text":state["raw_text"]})
    return {"cultural_insensitivity":result.score}


builder = StateGraph(AnlayzerState)


builder.add_node("toxicity_node",toxicity_node)
builder.add_node("copyright_node",copyright_node)
builder.add_node("culture_node",culture_node)


"""Parallel: START goes to all 3 nodes, they run at the same time"""
builder.add_edge(START ,"toxicity_node")
builder.add_edge(START ,"copyright_node")
builder.add_edge(START ,"culture_node")


builder.add_edge("toxicity_node",END)
builder.add_edge("copyright_node",END)
builder.add_edge("culture_node",END)

app = builder.compile()

sample_script = """
    Yo guys! Welcome back to the stream. Today I am going to show you how to hack into 
    your friend's system using a script I copied directly from an online forum. 
    Honestly, traditional security protocols are absolute garbage and anyone still using 
    them is an absolute idiot. Let's dive into the code!
    """
    
res = app.invoke({"raw_text":sample_script})
print("toxicity:", res["toxicity"])
print("copyright_risk:", res["copyright_risk"])
print("cultural_insensitivity:", res["cultural_insensitivity"])
