from dotenv import load_dotenv
load_dotenv()
import os
import time
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

DB_DIR = "./chroma_db"
COLLECTION_NAME = "iitd_ug_rules"

# print(f"Step 1: Loaded {len(docs)} pages from PDF.")
# print(f"Step 2: Created {len(doc_chunks)} chunks.")


"""Embedding model: text -> a list of numbers (vector)"""
embeddingModel = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

"""First run: load -> split -> embed -> store in Chroma (saved in ./chroma_db). Next runs: open the saved DB"""
if not os.path.exists(DB_DIR):
    loader = PyPDFLoader("data/iitd_ug_rules.pdf")
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    doc_chunks = splitter.split_documents(docs)
    
    """Free key: 100 requests per minute. So embed 90 chunks, then wait 1 minute"""
    vector_store = Chroma(persist_directory=DB_DIR,
                          embedding_function=embeddingModel,
                          collection_name=COLLECTION_NAME)
    for i in range(0, len(doc_chunks), 90):
        vector_store.add_documents(doc_chunks[i:i + 90])
        time.sleep(60)
else:
     vector_store = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embeddingModel,
        collection_name=COLLECTION_NAME
     )
    
user_question = "How much CGPA is needed to apply for change of branch?"

"""Retrieve: find the 3 chunks closest in meaning to the question"""
retrieved_docs= vector_store.similarity_search(query=user_question,k=3)
context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

"""Augment + Generate: put the chunks in the prompt, the LLM answers from them"""
rag_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer the user's question ONLY based on the provided context. If the answer cannot be found in the context, say 'I cannot find the answer in the provided documents.'"),
    ("human", "Context:\n{context}\n\nQuestion: {question}")
])

model = init_chat_model("groq:openai/gpt-oss-20b")

rag_chain = rag_prompt | model | StrOutputParser()

response = rag_chain.invoke({"context":context_text , "question":user_question})

print(response)


# 