from dotenv import load_dotenv

load_dotenv()

from langchain_community.document_loaders import TextLoader , PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

"""RecursiveCharacterTextSplitter: tries 

, then 
, then space, then any char"""
splitter =  RecursiveCharacterTextSplitter(chunk_size=300,chunk_overlap=40 ,  separators=["\n\n", "\n", " ", ""])

raw_string = """
Generative AI is transforming modern software engineering.
Developers build agents and RAG pipelines using LangChain and LCEL.
Text Splitters break large text into smaller, manageable chunks.
This prevents context window overflow and improves search precision.
"""

"""1. split_text: str -> list of str"""
string_chunks = splitter.split_text(raw_string)

print(string_chunks)
print(len(string_chunks))
print(type(string_chunks[0]))

"""2. split_documents: list of Documents -> smaller Documents (metadata kept)"""
loader = PyPDFLoader("data/iitd_ug_rules.pdf")
docs = loader.load()

docs_chunks = splitter.split_documents(docs)
print(docs_chunks[0].metadata)
print(len(docs_chunks))
print(type(docs_chunks[0]))