from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model

load_dotenv()

# temperature = 0 -> same answer every time
# temperature = 1 -> new answer every time

# Way 1: a separate class for each company
model1 = ChatMistralAI(model="open-mistral-nemo", temperature=0)
model2 = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Way 2: one function for every company, "provider:model"
model3 = init_chat_model("mistralai:open-mistral-nemo", temperature=1)
model4 = init_chat_model("google_genai:gemini-2.5-flash", temperature=1)

question = "Give me one name for a coffee shop. Only the name."

res1 = model1.invoke(question)
res2 = model2.invoke(question)
res3 = model3.invoke(question)
res4 = model4.invoke(question)

print(res1.content)
print(res2.content)
print(res3.content)
print(res4.content)
