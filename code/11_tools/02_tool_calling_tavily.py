import os
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_tavily import TavilySearch
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import ToolMessage


# ====================================================================
# 1. DEFINE TOOLS & REGISTRY
# ====================================================================
web_search_tool = TavilySearch(max_results=2)
tools = [web_search_tool]
tools_by_name = {t.name: t for t in tools}


# ====================================================================
# 2. DEFINE SYSTEM PROMPT TEMPLATE (Using MessagesPlaceholder)
# ====================================================================
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI research assistant with access to live internet search tools. Answer accurately based on verified search facts."),
    ("human", "{question}"),
    MessagesPlaceholder("tool_messages", optional=True)  # Dynamic slot for Tool Calls & Tool Results
])



# ====================================================================
# 3. BIND TOOLS TO LLM & CREATE FIRST CHAIN
# ====================================================================
llm = init_chat_model("groq:openai/gpt-oss-20b")
llm_with_tools = llm.bind_tools(tools)

# LCEL Chain: Formats Prompt -> Sends to Model with Tools
chain = prompt_template | llm_with_tools


# ====================================================================
# 4. STEP 1: ASK QUESTION (Chain formats prompt & model decides)
# ====================================================================
user_question = "What are the latest key features announced in Python 3.13 or 3.14?"

# Invoke initial chain
ai_response = chain.invoke({
    "question": user_question,
    "tool_messages": []
})

print(f"User Question: {user_question}\n")
print("1. LLM Tool Decision:", ai_response.tool_calls)


# ====================================================================
# 5. STEP 2: EXECUTE REQUESTED TOOL
# ====================================================================
tool_messages_history = [ai_response]

if ai_response.tool_calls:
    for tool_call in ai_response.tool_calls:
        # Dynamic Dictionary Dispatch
        selected_tool = tools_by_name[tool_call["name"]]
        tool_output = selected_tool.invoke(tool_call["args"])
        
        # Create ToolMessage
        tool_messages_history.append(
            ToolMessage(
                content=str(tool_output),
                tool_call_id=tool_call["id"]
            )
        )
    print("\n2. Tavily Tool Executed Successfully!")


# ====================================================================
# 6. STEP 3: FINAL GROUNDED ANSWER VIA PROMPT TEMPLATE
# ====================================================================
# Re-invoke chain with populated tool messages!
final_response = chain.invoke({
    "question": user_question,
    "tool_messages": tool_messages_history
})

print("\n3. Final Grounded Answer from LLM:")
print(final_response.content)