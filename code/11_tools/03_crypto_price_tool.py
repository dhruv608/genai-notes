import requests
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage


# 1. THE TOOL: calls a free price API
@tool
def get_crypto_price(symbol: str, currency: str) -> str:
    """Get the current price of one coin. symbol is the coin symbol, like BTC, ETH or DOGE. currency is USD or INR."""
    url = f"https://api.coinbase.com/v2/prices/{symbol}-{currency}/spot"
    response = requests.get(url)
    data = response.json()
    return data["data"]["amount"]


tools = [get_crypto_price]
tools_by_name = {t.name: t for t in tools}


# 2. GIVE THE TOOL TO THE MODEL
llm = init_chat_model("groq:openai/gpt-oss-20b")
llm_with_tools = llm.bind_tools(tools)


# 3. ASK: the model asks for the tool
messages = [HumanMessage(content="What is the price of Ethereum in rupees right now?")]
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)
print("Tool requested:", ai_message.tool_calls)


# 4. RUN the tool the model asked for
for tool_call in ai_message.tool_calls:
    selected_tool = tools_by_name[tool_call["name"]]
    tool_output = selected_tool.invoke(tool_call["args"])
    messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))
    print("Tool output:", tool_output)


# 5. FINAL ANSWER from the model
final_response = llm_with_tools.invoke(messages)
print("Final answer:", final_response.content)
