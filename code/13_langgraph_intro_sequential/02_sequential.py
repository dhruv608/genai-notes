import os

from dotenv import load_dotenv

load_dotenv()

from typing import TypedDict
from rich import print
"""State: the shared data that every node reads and updates"""
class State(TypedDict):
    raw_input : str
    edited_text : str
    script_text :str
    final_output:str


from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


model = init_chat_model("groq:openai/gpt-oss-20b")

editor_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert copyeditor. Clean up the raw text. Fix any grammatical errors and spelling mistakes, and smooth out the flow while keeping the core message intact. Return only the edited text."),
    ("human", "{text}"),
])

scriptwriter_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a charismatic YouTube content creator. Turn the text into a highly engaging, punchy, conversational video script hook. Make it sound like a real person speaking passionately. Return only the script content."),
    ("human", "{text}"),
])

translator_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert content localizer for the Indian market. Convert the script into natural, flowing 'Hinglish'. Do not translate sentence by sentence or repeat information. Alternate comfortably between Hindi and English, like an intellectual tech educator on a live stream. Keep the energy high! Return only the final Hinglish text."),
    ("human", "{text}"),
])

editor_chain = editor_prompt | model | StrOutputParser()
scriptwriter_chain = scriptwriter_prompt | model | StrOutputParser()
translator_chain = translator_prompt | model | StrOutputParser()


"""Node = a normal Python function: takes the state, returns only the keys it changes"""
def editor_node(state:State):
    """Stage 1: cleans up grammar and spelling"""
    text = editor_chain.invoke({"text": state["raw_input"]})
    return {"edited_text": text}

def scriptwriter_node(state:State):
    """Stage 2: turns the clean text into an engaging video script"""
    text = scriptwriter_chain.invoke({"text": state["edited_text"]})
    return {"script_text": text}

def tranlator_node(state:State):
    """Stage 3: translates the script into natural Hinglish"""
    text = translator_chain.invoke({"text": state["script_text"]})
    return {"final_output": text}


from langgraph.graph import StateGraph ,START , END


"""Build the graph: add nodes (steps), then edges (the order)"""
graph = StateGraph(State)

graph.add_node("editor", editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",tranlator_node)


graph.add_edge(START,"editor")
graph.add_edge("editor","scriptwriter")
graph.add_edge("scriptwriter","translator")
graph.add_edge("translator",END)


"""compile() turns the graph into a Runnable, so we can .invoke() it"""
app = graph.compile()


result = app.invoke({
    "raw_input" :"AI agents are the future of tech. They can think, plan, and act on their own. LangGraph helps you build these agents with proper control and memory."
})

print(result['final_output'])