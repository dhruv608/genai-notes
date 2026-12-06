# Conditional RAG

> Unit 4 · Agents with LangGraph · Lesson 20  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/conditional-rag/)

## 1. Architectural Purpose & Mental Model

In enterprise knowledge systems, dumping all company documents into a single monolithic vector store leads to **retrieval pollution** (e.g., searching for "late fees" retrieving internal academic probation policies instead of billing policies). Furthermore, simple conversational greetings (e.g., *"Hello, how are you?"*) should not trigger expensive vector similarity searches across millions of documents.

### The Solution: Adaptive RAG

An **Adaptive RAG Router** uses a fast, lightweight LLM classifier to determine user intent, dynamically routing the query:

1. **Academic Inquiries**: Routed to an isolated Academic Regulations vector store.
2. **Fee & Financial Inquiries**: Routed to an isolated Billing & Tuition vector store.
3. **General Chit-Chat**: Bypasses vector retrieval completely, generating a direct response and saving API latency and compute costs.

## 2. Architecture Diagram

```mermaid
flowchart LR
  START(["START"]) --> Q{"Query classifier"}
  Q -- "academic" --> A["Academic RAG node<br/><small>academics_handbook.pdf</small>"]
  Q -- "fee" --> F["Fee RAG node<br/><small>fee_structure.pdf</small>"]
  Q -- "general" --> G["General chat node<br/><small>direct LLM, no vector search</small>"]
  A --> END(["END"])
  F --> END
  G --> END
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef gate fill:#fdf1ec,stroke:#c9583a,color:#7a2e1a
classDef store fill:#f5f5f4,stroke:#57534e,color:#292524
classDef c0 fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef c1 fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
classDef c2 fill:#e3f5ee,stroke:#4aa58a,color:#14463a
classDef c3 fill:#f6f4f0,stroke:#a7a29a,color:#3f3b35
classDef c4 fill:#eef7f7,stroke:#1a5c5b,color:#0e3b3a
class START term
class Q gate
class A c0
class F c1
class G c2
class END term
```

## 3. Node Responsibilities & Prompts

- **Classifier Prompt**: Forces the model to return strictly one of three discrete tokens: `'academic'`, `'fee'`, or `'general'`.
- **Domain Retrievers**: Two completely independent FAISS vector indexes loaded from separate PDF files:
- `data/academics_handbook.pdf`
- `data/fee_structure.pdf`
- **Program-Aware Generator Prompt**: Personalizes the extracted answer to the student's enrolled programme (e.g., B.Tech vs MBA).

## 4. Production Python Implementation (`conditional_RAG.py`)

```text
import os
from dotenv import load_dotenv
load_dotenv()

from typing import TypedDict
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_mistralai import MistralAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langgraph.graph import START, END, StateGraph

# 1. State Schema
class CollegeBotState(TypedDict):
    query: str
    programme: str
    category: str
    context: str
    response: str

# 2. Model & Embedding Setup
model = init_chat_model("mistralai:mistral-small-2603")
embeddings = MistralAIEmbeddings(model="mistral-embed")
parser = StrOutputParser()

# 3. Helper: Build Independent Domain Vector Retrievers
def build_retriever(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)
    vector_store = FAISS.from_documents(chunks, embedding=embeddings)
    return vector_store.as_retriever(search_kwargs={"k": 3})

# Ingest isolated knowledge bases
academic_retriever = build_retriever("data/academics_handbook.pdf")
fee_retriever = build_retriever("data/fee_structure.pdf")

# 4. Prompts
classifier_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a smart college front-desk classifier. 
Classify the following query into EXACTLY ONE of these categories:
- 'academic': for attendance, exams, grading, credits, course structure, degree requirements.
- 'fee': for tuition, payment, refund, late charges, scholarships.
- 'general': for greetings, casual chit-chat, or general questions.
Return ONLY the single word in lowercase: 'academic', 'fee', or 'general'."""),
    ("human", "Query:\n{query}")
])

rag_response_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful college assistant assisting a {programme} student.
Use the provided official context from college documents to answer accurately.
Highlight rules specific to {programme}. If not found in context, state so politely.
Official Context:
{context}"""),
    ("human", "{query}")
])

general_response_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly college assistant chatting with a {programme} student. Answer politely using general knowledge."),
    ("human", "{query}")
])

# 5. Worker Nodes
def classify_node(state: CollegeBotState) -> dict:
    chain = classifier_prompt | model | parser
    category = chain.invoke({"query": state["query"]}).strip().lower()
    return {"category": category}

def academic_rag_node(state: CollegeBotState) -> dict:
    docs = academic_retriever.invoke(state["query"])
    context_text = "\n\n".join([doc.page_content for doc in docs])
    chain = rag_response_prompt | model | parser
    reply = chain.invoke({
        "programme": state["programme"],
        "context": context_text,
        "query": state["query"]
    })
    return {"context": context_text, "response": reply}

def fee_rag_node(state: CollegeBotState) -> dict:
    docs = fee_retriever.invoke(state["query"])
    context_text = "\n\n".join([doc.page_content for doc in docs])
    chain = rag_response_prompt | model | parser
    reply = chain.invoke({
        "programme": state["programme"],
        "context": context_text,
        "query": state["query"]
    })
    return {"context": context_text, "response": reply}

def general_chat_node(state: CollegeBotState) -> dict:
    chain = general_response_prompt | model | parser
    reply = chain.invoke({
        "programme": state["programme"],
        "query": state["query"]
    })
    return {"response": reply, "context": "No documents retrieved (General Chat)"}

# 6. Routing Function
def route_query(state: CollegeBotState) -> str:
    category = state.get("category", "general")
    if category in ["academic", "fee"]:
        return category
    return "general"

# 7. Construct Graph
builder = StateGraph(CollegeBotState)

builder.add_node("classifier", classify_node)
builder.add_node("academic", academic_rag_node)
builder.add_node("fee", fee_rag_node)
builder.add_node("general", general_chat_node)

builder.add_edge(START, "classifier")

builder.add_conditional_edges(
    "classifier",
    route_query,
    {
        "academic": "academic",
        "fee": "fee",
        "general": "general"
    }
)

builder.add_edge("academic", END)
builder.add_edge("fee", END)
builder.add_edge("general", END)

app = builder.compile()

# 8. Execution Demo
test_query = "What is the penalty if I pay my tuition fee 2 weeks late?"
result = app.invoke({
    "query": test_query,
    "programme": "B.Tech Computer Science"
})

print(f"Detected Category: [bold yellow]{result['category']}[/bold yellow]")
print(f"AI Response:\n{result['response']}")
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 5. Key Takeaways

- **Zero Vector Overhead for Chit-Chat**: General greetings bypass vector retrieval, saving latency and vector database query costs.
- **Segregated Knowledge Silos**: Domain-specific PDFs live in isolated vector stores, preventing cross-domain retrieval hallucination.
- **Contextual Personalization**: User metadata (`programme: B.Tech`) is passed to the generation prompt alongside retrieved context to give tailored student guidance.

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).
