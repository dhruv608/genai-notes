from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

load_dotenv()

model = init_chat_model("mistralai:open-mistral-nemo", temperature=0)

state = input("Enter the state name: ")

# 1. Plain f-string (long answer)
res1 = model.invoke(f"What is the capital of {state}?")

# 2. Messages: system = rules, human = question
messages = [
    SystemMessage("Answer in one word."),
    HumanMessage(f"What is the capital of {state}?"),
]
res2 = model.invoke(messages)

# 3. PromptTemplate: one plain text prompt
template3 = PromptTemplate.from_template("What is the capital of {state}?")
prompt3 = template3.invoke({"state": state})
res3 = model.invoke(prompt3)

# 4. ChatPromptTemplate.from_template: one human message
template4 = ChatPromptTemplate.from_template("What is the capital of {state}?")
prompt4 = template4.invoke({"state": state})
res4 = model.invoke(prompt4)

# 5. ChatPromptTemplate.from_messages: system + human messages
template5 = ChatPromptTemplate.from_messages([
    ("system", "Answer in one word."),
    ("human", "What is the capital of {state}?"),
])
prompt5 = template5.invoke({"state": state})
res5 = model.invoke(prompt5)

print(res1.content)
print(res2.content)
print(res3.content)
print(res4.content)
print(res5.content)

