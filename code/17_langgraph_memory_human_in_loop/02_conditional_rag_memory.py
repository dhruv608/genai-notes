from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder 
import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph.message import add_messages
from langgraph.graph import START , END , StateGraph
from typing import Annotated , TypedDict
from langchain_community.document_loaders import PyPDFLoader
from langgraph.checkpoint.memory import MemorySaver


"""Embedding model: runs on your computer, no key, no limit"""
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
parser = StrOutputParser()
model = init_chat_model("groq:openai/gpt-oss-20b")


def build_vectorstore(pdf_path:str, name:str):
    """First run: load PDF, split, embed, save in Chroma. Next runs: open the saved DB"""
    db_dir = f"chroma_db/{name}"
    if not os.path.exists(db_dir):
        loader=PyPDFLoader(pdf_path)
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap = 50)
        chunks = splitter.split_documents(docs)

        return Chroma.from_documents(documents=chunks , embedding=embeddings,
                                     persist_directory=db_dir, collection_name=name)
    return Chroma(persist_directory=db_dir, embedding_function=embeddings, collection_name=name)

academic_db = build_vectorstore("data/academics_handbook.pdf", "academics")
fee_db = build_vectorstore("data/fee_structure.pdf", "fees")


classifier_prompt = ChatPromptTemplate.from_messages([
   ("system",""" Classify the student message into EXACTLY ONE category:
- 'academic': attendance, exams, grading, credits, syllabus, degree rules.
- 'fee': tuition, payment, refund, late fees, scholarships.
- 'general': greetings, introductions, casual chat, or personal questions.
Return ONLY one word in lowercase: academic, fee, or general. """),
    ("human","{query}")
])

rag_response_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful college assistant assisting a {programme} student.
Use the official context below to answer accurately. Highlight details for {programme}.
If not found in context, politely say it's not in the documents.
Context:
{context}"""),
    MessagesPlaceholder(variable_name="messages")
])


general_response_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly college assistant for a {programme} student. Chat warmly and answer politely."),
    MessagesPlaceholder(variable_name="messages")
])


class State(TypedDict):
    programme :str
    messages:Annotated[list,add_messages]
    query_type: str
    retrieved_context:str


def classifier_node(state:State) -> dict:
    """Classifies the latest user message."""
    last_message = state["messages"][-1].content
    chain =  classifier_prompt | model | parser

    category = chain.invoke({"query":last_message}).strip().lower()

    if "academic" in category:
        detected = "academic"
    elif "fee" in category:
        detected = "fee"
    else:
        detected = "general"
    return {"query_type":detected}

def academic_rag_node(state:State) -> dict:
    """Direct similarity search on academic database."""
    last_message = state["messages"][-1].content
    docs = academic_db.similarity_search(query=last_message,k=4)
    context_text = "\n\n".join([doc.page_content for doc in docs])
    return {"retrieved_context":context_text}



def fee_rag_node(state: State) -> dict:
    """Direct similarity search on fee database."""
    last_message = state["messages"][-1].content
    docs = fee_db.similarity_search(query=last_message, k=4)
    context_text = "\n\n".join([doc.page_content for doc in docs])

    return {"retrieved_context": context_text}


def general_node(state: State) -> dict:
    """Bypasses database search for greetings and casual talk."""
    return {"retrieved_context": "NO_RETRIEVAL_NEEDED"}



def response_node(state:State) -> dict:
    """Generates final answer and appends to message history."""
   
    programme= state.get("programme","BCA")
    context = state["retrieved_context"]

    if context =="NO_RETRIEVAL_NEEDED":
        chain = general_response_prompt|model|parser
        ai_reply = chain.invoke({"programme":programme,
                                  "messages":state["messages"]})
    else:
        chain = rag_response_prompt | model | parser
        ai_reply = chain.invoke({
            "programme":programme,
            "context":context,
            "messages":state["messages"]
        })
    return {"messages":[("ai",ai_reply)]}

def router_query(state:State)->str:
    if state["query_type"] =="academic":
        return "academic_rag"
    elif state["query_type"] =="fee":
        return "fee_rag"
    else:
        return "general"

workflow = StateGraph(State)


workflow.add_node("classifier",classifier_node)
workflow.add_node("academic_rag",academic_rag_node)
workflow.add_node("fee_rag",fee_rag_node)
workflow.add_node("general",general_node)
workflow.add_node("response",response_node)



workflow.add_edge(START ,"classifier")
workflow.add_conditional_edges("classifier",router_query)
workflow.add_edge("academic_rag","response")
workflow.add_edge("fee_rag","response")
workflow.add_edge("general","response")
workflow.add_edge("response",END)


"""Same routing graph as the conditional topic + MemorySaver: follow-up questions now work"""
memory = MemorySaver()

app = workflow.compile(checkpointer=memory)

student_progamme = "BCA"

config = {"configurable":{"thread_id":"dhruv_session_1"}}

print("College Assistant Ready! (Type 'exit' to quit)\n")


while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ["exit" , "quit"]:
        break

    result = app.invoke({
        "programme" : student_progamme,
        "messages":[("human",user_input)]
    },config=config)

    print(f'Ai:{result["messages"][-1].content}\n')
