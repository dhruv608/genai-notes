from dotenv import load_dotenv
load_dotenv()


from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
from langchain.chat_models import init_chat_model
from rich import print


model = init_chat_model("mistralai:mistral-small-2603", temperature=0.7)

chat_history = [
    SystemMessage(content="You are a helpful coding tutor. Keep answers brief.")
]


print(SystemMessage(content="You are a helpful coding tutor. Keep answers brief."))
print("welcome to chatbot type exit to quit")

while True:
    user_input = input("You : ask any think: ")
    if user_input == "exit":
        break
    chat_history.append(HumanMessage(content=user_input))
    
    response = model.invoke(chat_history)
    
    chat_history.append(AIMessage(content=response.content))
    
    print(f"Bot: {response.content}")

print(chat_history)
    
        
