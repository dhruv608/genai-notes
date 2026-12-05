from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from langchain.chat_models import init_chat_model

model = init_chat_model("mistralai:mistral-small-2603", temperature=0.7)

# 1. Define Template with placeholder in the middle
template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful and concise AI tutor."),
    ("placeholder", "{chat_history}"),  # Dynamic message list slot
    ("human", "{question}")             # Current user question
])

# 2. History Storage
chat_history = []

print("welcome to chatbot - Type 'exit' to quit")

while True:
    user_query = input("You: ")
    if user_query.lower() == "exit":
        break

    # Step A: Format template with history and current question
    formatted_prompt = template.invoke({
        "chat_history": chat_history,
        "question": user_query
    })

    # Step B: Call the model
    response = model.invoke(formatted_prompt)

    print("AI:", response.content)
    print()

    # Step C: Update history for the next iteration
    chat_history.append(HumanMessage(content=user_query))
    chat_history.append(AIMessage(content=response.content))