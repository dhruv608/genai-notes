from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.messages import HumanMessage, ToolMessage, SystemMessage

model = init_chat_model("groq:openai/gpt-oss-20b")

@tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

tools = [add, multiply]
model_with_tools = model.bind_tools(tools)
tools_by_name = {t.name: t for t in tools}

messages = [SystemMessage("use add and multiply tool for adding and multiplication")]

while True:
    prompt = input("human : (enter exit to leave)")
    if prompt == "exit":
        break
    messages.append(HumanMessage(content=prompt))

    ai_message = model_with_tools.invoke(messages)
    messages.append(ai_message)

    if ai_message.tool_calls:
        for tool_call in ai_message.tool_calls:
            tool_name = tool_call["name"]
            selected_tool = tools_by_name[tool_name]
            argument = tool_call["args"]
            tool_output = selected_tool.invoke(argument)
            messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))
            print("Tool Output:", tool_output)

        ai_message = model.invoke(messages)
        messages.append(ai_message)

    print(f"ai: {ai_message.content}")
