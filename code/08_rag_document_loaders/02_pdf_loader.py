from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import PyPDFLoader

parser = StrOutputParser()


"""PyPDFLoader: one PDF -> 1 Document per page"""
path = "data/iitd_ug_rules.pdf"

pdfLoader = PyPDFLoader(path)

docs = pdfLoader.load()


print(len(docs))
page1 = docs[0]
print(page1.page_content)
print("-----------------")
print(page1.metadata)

model = init_chat_model("groq:openai/gpt-oss-20b")
parser = StrOutputParser()


