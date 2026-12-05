from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together."""
    return a * b

tools = [add, multiply]
tools_by_name = {t.name: t for t in tools}

llm = init_chat_model("groq:openai/gpt-oss-20b")
llm_with_tools = llm.bind_tools(tools)

query = "What is 45 multiplied by 12?"
messages = [HumanMessage(content=query)]

ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

print("Tool Requested by LLM:", ai_message.tool_calls)

for tool_call in ai_message.tool_calls:
    selected_tool = tools_by_name[tool_call["name"]]

    tool_output = selected_tool.invoke(tool_call["args"])

    messages.append(ToolMessage(
        content=str(tool_output),
        tool_call_id=tool_call["id"]
    ))

print("Tool Output:", tool_output)

final_response = llm_with_tools.invoke(messages)

print("\nFinal Answer:")
print(final_response.content)
