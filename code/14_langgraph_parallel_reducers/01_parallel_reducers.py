import re
from typing import TypedDict , Annotated
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph , END , START
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rich import print
parser = StrOutputParser()

model = init_chat_model("mistralai:open-mistral-nemo")



"""Reducer: tells LangGraph how to MERGE updates from parallel nodes, instead of overwriting"""
def merge_score_dicts(existing : dict , newUpdate:dict) -> dict:
    if existing is None:
        return newUpdate
    return {**existing, **newUpdate}


"""Annotated[type, reducer]: this key uses our reducer"""
class AnlayzerState(TypedDict):
    raw_text : str
    safety_scores :Annotated[dict[str,int],merge_score_dicts]


toxicity_prompt = ChatPromptTemplate.from_messages(
    [
    ("system","""Analyze the following text for profanity, aggression, hate speech, or toxicity. 
        Provide a score from 0 to 100, where 0 means perfectly clean and 100 means highly toxic. 
        Return ONLY the plain integer number, nothing else.\n\n"""),
    ("human", "Text:\n{raw_text}")
    ])

copyright_prompt = ChatPromptTemplate.from_messages(
    [
    ("system","""Analyze the following text. Judge if it sounds heavily plagiarized, unoriginal,
        or presents a corporate trademark risk. Provide a score from 0 to 100,
        where 0 means entirely original and 100 means high risk
        Return ONLY the plain integer number, nothing else.\n\n"""),
    ("human", "Text:\n{raw_text}")
    ])

culture_prompt = ChatPromptTemplate.from_messages(
    [
    ("system","""Analyze the following text for regional sensitivities, political landmines,
        or cultural insensitivity that might offend a global audience. Provide a score from 0 to 100,
        where 0 means completely safe and 100 means highly offensive.
        Return ONLY the plain integer number, nothing else.\n\n"""),
    ("human", "Text:\n{raw_text}")
    ])




def to_score(text:str) -> int:
    """LLM returns text like '85' or '85.' -> pull out the number so state really holds an int"""
    match = re.search(r"\d+", text)
    return int(match.group()) if match else -1


def toxicity_node(state :AnlayzerState) -> dict:
    chain = toxicity_prompt | model | parser
    score = chain.invoke({"raw_text":state["raw_text"]})
    return {"safety_scores":{"toxicity":to_score(score)}}

def copyright_node(state :AnlayzerState) -> dict:
    chain = copyright_prompt | model | parser
    score = chain.invoke({"raw_text":state["raw_text"]})
    return {"safety_scores":{"copyright_risk":to_score(score)}}

def culture_node(state :AnlayzerState) -> dict:
    chain = culture_prompt | model | parser
    score = chain.invoke({"raw_text":state["raw_text"]})
    return {"safety_scores":{"cultural_insensitivity":to_score(score)}}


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
    
inital_state = {
    "raw_text":sample_script,
    "safety_scores":{}
}
res = app.invoke(inital_state)
print(res['safety_scores'])