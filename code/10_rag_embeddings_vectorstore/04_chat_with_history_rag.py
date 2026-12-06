from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.chains import create_history_aware_retriever, create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

# 1. LLM and embedding model
llm = init_chat_model("groq:openai/gpt-oss-20b")
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

# 2. Open the vector store made by 01_simple_rag.py (from data/iitd_ug_rules.pdf)
vector_store = Chroma(
    persist_directory="./chroma_db",
    collection_name="iitd_ug_rules",
    embedding_function=embeddings,
)
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# 3. Sub-Chain 1: History-Aware Query Reformulation Prompt
contextualize_q_system_prompt = (
    "Given a chat history and the latest user question "
    "which might reference context in the chat history, "
    "formulate a standalone question which can be understood "
    "without the chat history. Do NOT answer the question, "
    "just reformulate it if needed and otherwise return it as is."
)
contextualize_q_prompt = ChatPromptTemplate.from_messages([
    ("system", contextualize_q_system_prompt),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}"),
])

history_aware_retriever = create_history_aware_retriever(
    llm, retriever, contextualize_q_prompt
)

# 4. Sub-Chain 2: Question-Answering Prompt Grounded in Context
qa_system_prompt = (
    "You are an assistant for question-answering tasks. "
    "Use the following pieces of retrieved context to answer "
    "the question. If you don't know the answer, say that you "
    "don't know. Keep the answer concise.\n\n"
    "{context}"
)
qa_prompt = ChatPromptTemplate.from_messages([
    ("system", qa_system_prompt),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}"),
])

question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)
rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)

# 5. Multi-Turn Interactive Execution Loop
chat_history = []
print("=== CONVERSATIONAL RAG (Type 'exit' to quit) ===\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    # Execute chain with both query and accumulated history
    response = rag_chain.invoke({
        "input": user_input,
        "chat_history": chat_history
    })

    print(f"\nAI: {response['answer']}\n")

    # Update conversational history
    chat_history.append(HumanMessage(content=user_input))
    chat_history.append(AIMessage(content=response["answer"]))
