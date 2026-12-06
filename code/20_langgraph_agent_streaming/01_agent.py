from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition

"""Tools: normal Python functions. The docstring tells the LLM when to use each one"""
@tool
def calculate_cgpa(grade_points: list[float], credits: list[float]) -> float:
    """Calculate CGPA from the grade point and the credits of each course."""
    total = sum(g * c for g, c in zip(grade_points, credits))
    return round(total / sum(credits), 2)

@tool
def credits_needed(programme: str) -> str:
    """Total credits needed to graduate. programme is 'B.Tech' or 'B.Des'."""
    table = {"b.tech": "142-155 credits", "b.des": "143 credits"}
    return table.get(programme.lower(), "unknown programme")

tools = [calculate_cgpa, credits_needed]

"""The LLM knows the tools. It decides when to call them"""
model = init_chat_model("groq:openai/gpt-oss-20b")
model_with_tools = model.bind_tools(tools)

def llm_call(state: MessagesState):
    """The LLM reads all messages and either answers or asks for a tool"""
    return {"messages": [model_with_tools.invoke(state["messages"])]}

graph = StateGraph(MessagesState)
graph.add_node("llm_call", llm_call)
graph.add_node("tools", ToolNode(tools))

graph.add_edge(START, "llm_call")
"""tools_condition: if the LLM asked for a tool, go to 'tools'. If not, go to END"""
graph.add_conditional_edges("llm_call", tools_condition)
graph.add_edge("tools", "llm_call")

app = graph.compile()

question = "My grade points are 9, 8 and 10 in courses of 4, 3 and 2 credits. What is my CGPA? And how many credits does a B.Tech need?"
result = app.invoke({"messages": [("user", question)]})

for message in result["messages"]:
    message.pretty_print()
