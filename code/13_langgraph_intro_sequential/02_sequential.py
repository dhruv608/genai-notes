import os

from dotenv import load_dotenv

load_dotenv()

from typing import TypedDict
from rich import print
"""State: the shared data that every node reads and updates"""
class pipelinestate(TypedDict):
    raw_input : str
    edited_text : str
    script_text :str
    final_output:str


from langchain.chat_models import init_chat_model


model = init_chat_model("mistralai:open-mistral-nemo")

"""Node = a normal Python function: takes the state, returns only the keys it changes"""
def editor_node(state:pipelinestate):
    """Stage 1 cleans up the grammer and removes types mistake and refine the tone"""
    
    prompt = (
        f"""
        You are an expert copyeditor. Clean up the following raw text. 
        Fix any grammatical errors, spelling mistakes, and smooth out the transition flow 
        while keeping the core message intact. Return only the edited text.\n\n"
        Text:\n{state['raw_input']}
        """
    )
    response = model.invoke(prompt)
    
    return {"edited_text":response.content.strip()}

def scriptwriter_node(state:pipelinestate):
    """Stage 2: Formats the clean text into an engaging video script style."""
    
    prompt = (
        "You are a charismatic YouTube content creator. Take this edited text and transform "
        "it into a highly engaging, punchy, conversational video script hook. Make it sound "
        "like a real person speaking passionately. Return only the script content.\n\n"
        f"Edited Text:\n{state['edited_text']}"
    )
    
    response = model.invoke(prompt)
    return {"script_text": response.content.strip()}
        
        
def tranlator_node(state:pipelinestate):
    """Stage 3: Translates the script into natural flowing Hinglish."""
        
    prompt = (
        "You are an expert content localizer for the Indian market. Take the following script "
        "and convert it into natural, flowing 'Hinglish'. Do not simply translate it sentence-by-sentence "
        "or repeat information. Alternating comfortably between Hindi and English phrases just like "
        "an intellectual tech educator would speak naturally on a live stream. Keep the energy high! "
        "Return only the final Hinglish text.\n\n"
        f"Script:\n{state['script_text']}"
    )
    
    response = model.invoke(prompt)
    return {"final_output": response.content.strip()}




from langgraph.graph import StateGraph ,START , END


"""Build the graph: add nodes (steps), then edges (the order)"""
graph = StateGraph(pipelinestate)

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