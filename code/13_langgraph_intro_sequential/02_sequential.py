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

"""Node = a normal Python function: takes the state, returns only the keys it changes"""
def editor_node(state:State):
    """Stage 1: cleans up grammar and spelling"""
    prompt = ChatPromptTemplate.from_template(
        "You are an expert copyeditor.\n"
        "Fix the grammar and spelling of the text below. Keep the meaning and the tone.\n"
        "Return only the edited text.\n\n"
        "Text:\n{text}"
    )
    chain = prompt | model | StrOutputParser()
    text = chain.invoke({"text": state["raw_input"]})
    return {"edited_text": text}

def scriptwriter_node(state:State):
    """Stage 2: turns the clean text into a short video script"""
    prompt = ChatPromptTemplate.from_template(
        "You are a YouTube scriptwriter.\n"
        "Turn the text below into a short, punchy video script that sounds like a person speaking.\n"
        "Start with a strong hook and keep it under 80 words.\n"
        "Return only the script.\n\n"
        "Text:\n{text}"
    )
    chain = prompt | model | StrOutputParser()
    text = chain.invoke({"text": state["edited_text"]})
    return {"script_text": text}

def tranlator_node(state:State):
    """Stage 3: translates the script into natural Hinglish"""
    prompt = ChatPromptTemplate.from_template(
        "You are an Indian tech educator who speaks natural Hinglish.\n"
        "Rewrite the script below in Hinglish, mixing Hindi and English the way people really talk.\n"
        "Do not translate word by word. Keep the energy high.\n"
        "Return only the Hinglish script.\n\n"
        "Script:\n{text}"
    )
    chain = prompt | model | StrOutputParser()
    text = chain.invoke({"text": state["script_text"]})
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