from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from langchain_core.document_loaders import BaseLoader
parser = StrOutputParser()
model = init_chat_model("groq:openai/gpt-oss-20b")
"""TextLoader: one .txt file -> 1 Document"""
txtLoader = TextLoader("data/sample_notes.txt", encoding="utf-8")

print(type(txtLoader)) # class
print(isinstance(txtLoader, BaseLoader)) # TRUE

"""load() gives a list of Documents: page_content + metadata"""
docs = txtLoader.load()

print(len(docs)) # -> 1
print(docs)
print(docs[0].page_content)



    