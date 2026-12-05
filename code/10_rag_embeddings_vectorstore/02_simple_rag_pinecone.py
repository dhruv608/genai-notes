import os
import time
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

"""Embedding model: text -> a list of numbers (vector)"""
embeddingModel = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

"""First run: load -> split -> embed -> store in Pinecone (in the cloud). Next runs: open the same index"""
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
vector_count = pc.Index(INDEX_NAME).describe_index_stats().total_vector_count

if vector_count == 0:
    loader = PyPDFLoader("data/iitd_ug_rules.pdf")
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    doc_chunks = splitter.split_documents(docs)

    vector_store = PineconeVectorStore.from_documents(
        documents=doc_chunks,
        embedding=embeddingModel,
        index_name=INDEX_NAME,
    )
    time.sleep(10)
else:
    vector_store = PineconeVectorStore(index_name=INDEX_NAME, embedding=embeddingModel)

user_question = "How much attendance is needed to request an I grade?"

"""Retrieve: find the 3 chunks closest in meaning to the question"""
retrieved_docs = vector_store.similarity_search(query=user_question, k=3)
context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

"""Augment + Generate: put the chunks in the prompt, the LLM answers from them"""
rag_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer the user's question ONLY based on the provided context. If the answer cannot be found in the context, say 'I cannot find the answer in the provided documents.'"),
    ("human", "Context:\n{context}\n\nQuestion: {question}")
])

model = init_chat_model("groq:openai/gpt-oss-20b")

rag_chain = rag_prompt | model | StrOutputParser()

response = rag_chain.invoke({"context": context_text, "question": user_question})

print(response)
