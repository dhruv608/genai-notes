from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
model = init_chat_model(model="mistralai:open-mistral-nemo")

prompt = ChatPromptTemplate.from_messages(
    [("system","You are a concise geography expert. Answer in small paragraph"),
     ("human","what is captial of {state}")]
)
parser = StrOutputParser()

chain = prompt | model | parser

# res = chain.invoke({"state":"punjab"})
# print(res)

# for chunk in chain.stream({"state":"Maharashtra"}):
#     print(chunk,end="",flush=True)

states_list = [
    {"state": "Gujarat"},
    {"state": "Kerala"},
    {"state": "Rajasthan"}
]

batch_result = chain.batch(states_list)

for item in batch_result:
    print(item)
