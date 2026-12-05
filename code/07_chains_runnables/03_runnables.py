from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rich import print

model = init_chat_model(model="mistralai:open-mistral-nemo")
parser = StrOutputParser()

prompt1 = ChatPromptTemplate.from_template(
    "What is a catchy company name for a business that makes {product}? Give ONLY the name in 2-3 words."
)
chain1  = prompt1 | model | parser

prompt2 = ChatPromptTemplate.from_template(
    "Write a punchy 1-line advertising slogan for a company named {company_name}."
)
chain2 = prompt2 | model | parser

chain = ({'company_name':chain1} | chain2)

slogan = chain.invoke({"product":"cool lightweight laptop"})
print(slogan)
