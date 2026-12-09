import os 
from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model

model = init_chat_model("groq:openai/gpt-oss-20b")


"""Memory by hand: a chat is just a list, so we keep the list ourselves"""
history = []                          # everything said so far: our own memory

while True:
    question = input("You: ")
    if question == "exit":
        break
    history.append(("human", question))
    response = model.invoke(history)  # the model sees the whole list
    history.append(response)          # we add the reply to the list
    print("AI:", response.content)
