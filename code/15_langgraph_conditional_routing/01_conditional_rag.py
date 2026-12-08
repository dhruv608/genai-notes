from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain.chat_models import init_chat_model
from typing import TypedDict , Annotated
from langgraph.graph.message import add_messages
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph import START , END , StateGraph
"""Embedding model: runs on your computer, no key, no limit"""
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
parser = StrOutputParser()
"""One retriever per PDF. First run: load -> split -> embed -> save in Chroma. Next runs: open the saved DB"""
def build_retriver(pdf_path : str, name : str):
    db_dir = f"chroma_db/{name}"
    if not os.path.exists(db_dir):
        loader = PyPDFLoader(pdf_path)
        docs = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size = 500 , chunk_overlap=50)
        chunks = splitter.split_documents(docs)
        vectorStore = Chroma.from_documents(chunks, embedding=embeddings,
                                            persist_directory=db_dir, collection_name=name)
    else:
        vectorStore = Chroma(persist_directory=db_dir, embedding_function=embeddings,
                             collection_name=name)
    return vectorStore.as_retriever(search_kwargs={"k":4})

acedemic_retriever = build_retriver("data/academics_handbook.pdf", "academics")
fee_retriever = build_retriver("data/fee_structure.pdf", "fees")

model = init_chat_model("groq:openai/gpt-oss-20b")



    

classifier_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a smart college front-desk classifier. 
Classify the following student query into EXACTLY ONE of these categories:
- 'academic': for attendance, exams, grading, credits, promotion, course structure, degree requirements.
- 'fee': for tuition, payment, refund, late charges, scholarships, or money-related topics.
- 'general': for greetings, casual chit-chat, or general questions not related to college rules/fees.
Return ONLY the single word in lowercase: 'academic', 'fee', or 'general'."""),
    ("human", "Query:\n{query}")
])

rag_response_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful college assistant assisting a {programme} student.
Use the provided official context from college documents to answer the student's question accurately.
If the context mentions specific figures or rules for different programmes, highlight the one relevant to {programme}.
If the answer is not found in the context, politely state that you could not find the information in the official documents.
Official Context:
{context}"""),
    ("human", "{query}")
])


general_response_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly, welcoming college assistant chatting with a {programme} student. Answer their question politely using your general knowledge."),
    ("human", "{query}")
])

class State(TypedDict):
    programme :str
    message :Annotated[list,add_messages]
    query_type: str
    retrieved_context : str
    
def classifier_node(state:State)->dict:
    """Classifies user query using ChatPromptTemplate & LLM."""
    last_user_message = state["message"][-1].content
    
    chain = classifier_prompt | model | parser
    
    category = chain.invoke({"query":last_user_message}).strip().lower()
    
    if "academic" in category:
        detected = "academic"
    elif "fee" in category:
        detected = "fee"
    else:
        detected="general"
    
    return {"query_type":detected}

def academic_rag_node(state:State)->dict:
    """Retrieves relevant chunks from the Academics Handbook."""
    last_user_messsage = state["message"][-1].content
    docs = acedemic_retriever.invoke(last_user_messsage)
    context_text = "\n\n".join([doc.page_content for doc in docs])
    return {"retrieved_context":context_text}

def fee_rag_node(state: State) -> dict:
    """Retrieves relevant chunks from the Fee Structure PDF."""
    last_user_message = state["message"][-1].content
    docs = fee_retriever.invoke(last_user_message)
    context_text = "\n\n".join([doc.page_content for doc in docs])
    return {"retrieved_context": context_text}

def general_node(state: State) -> dict:
    """Bypasses vector search completely."""
    return {"retrieved_context": "NO_RETRIEVAL_NEEDED"}

def response_node(state:State)->dict:
    """Generates personalized final response using ChatPromptTemplates."""
    last_user_message = state["message"][-1].content
    programme = state.get("programme","student")
    context = state["retrieved_context"]
    
    if context =="NO_RETRIEVAL_NEEDED":
        chain = general_response_prompt | model |parser 
        ai_reply = chain.invoke({
            "programme":programme,
            "query":last_user_message
        })
    else:
        chain = rag_response_prompt | model |parser
        ai_reply = chain.invoke({
            "programme":programme,
            "context":context,
            "query":last_user_message                    
        })
    
    return {"message":[("ai",ai_reply)]}


"""Router: reads the state, returns the NAME of the next node"""
def route_query(state:State) -> str:
    """Traffic officer: routes to academic_rag, fee_rag, or general."""
    if state["query_type"] == "academic":
        return "academic_rag"
    elif state["query_type"] == "fee":
        return "fee_rag"
    else:
        return "general"


workflow = StateGraph(State)

workflow.add_node("classifier", classifier_node)
workflow.add_node("academic_rag", academic_rag_node)
workflow.add_node("fee_rag", fee_rag_node)
workflow.add_node("general", general_node)
workflow.add_node("response", response_node)


# Add Edges
workflow.add_edge(START, "classifier")
# Conditional Edge (Branching)
workflow.add_conditional_edges("classifier", route_query)
# Fan-in to Response Node
workflow.add_edge("academic_rag", "response")
workflow.add_edge("fee_rag", "response")
workflow.add_edge("general", "response")
# Exit
workflow.add_edge("response", END)
# Compile the Graph App
app = workflow.compile()


#Interactive Terminal Runner

if __name__ == "__main__":
    print("\n 🎓 Welcome to the University AI Assistant!\n")
    print("Select your Programme:")
    print("1. BCA")
    print("2. BBA")
    print("3. B.Com (H)")
    choice = input("\nEnter 1, 2, or 3: ").strip()
    programme_map = {"1": "BCA", "2": "BBA", "3": "B.Com (H)"}
    student_programme = programme_map.get(choice, "BCA")
    print(f"\nProfile Set: {student_programme} Student.\n")
    while True:
        user_query = input("\n[You]: ")
        if user_query.lower() in ["exit", "quit", "q"]:
            break
        result = app.invoke({
            "programme": student_programme,
            "message": [("human", user_query)]
        })
        ai_message = result["message"][-1].content
        print(f"\n Ai :{ai_message}")