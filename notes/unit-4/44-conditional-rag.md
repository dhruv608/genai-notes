# Conditional RAG

> Unit 4 · Workflows with LangGraph · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/conditional-rag/)

## 1. The Project: One Bot, Two PDFs

We build a college assistant that searches only the right document.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 2. What Is Conditional RAG?

> **Definition.** **Conditional RAG** means a **classifier** picks the route first, and **only that route searches** its document.

> **Same pattern as Conditional Edges.** The new part is that each branch now searches a PDF. **Only one retrieval node runs.** The classifier writes `query_type` into the state. A router function reads it. The chosen node fills `retrieved_context`, and one `response` node writes the answer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 3. Build It: One Retriever per PDF

Each PDF becomes its own searchable store.

```text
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
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 4. Build It: State and Classifier

The state carries the data. The first node reads the question and picks one of three labels.

```text
class State(TypedDict):
    programme :str
    message :Annotated[list,add_messages]
    query_type: str
    retrieved_context : str
    
```

```text
"""The classifier asks the model for ONE label. Structured output keeps it clean"""
class Route(BaseModel):
    query_type : Literal["academic", "fee", "general"]

classifier_model = model.with_structured_output(Route)
```

```text
def classifier_node(state:State)->dict:
    """Classifies the latest user message into one of three labels."""
    last_user_message = state["message"][-1].content

    decision = classifier_model.invoke(
        "Classify this student query. "
        "academic = attendance, exams, grading, credits, degree rules. "
        "fee = tuition, payment, refund, late charges, scholarships. "
        "general = greetings and casual chat.\n\n"
        f"Query: {last_user_message}"
    )

    return {"query_type":decision.query_type}
```

> **The model returns one of three labels.** The router never gets a surprise, and no cleanup code is needed.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 5. Build It: Router and Retrieval Nodes

A small function turns the label into the next node.

```text
def route_query(state:State) -> str:
    """Traffic officer: routes to academic_rag, fee_rag, or general."""
    if state["query_type"] == "academic":
        return "academic_rag"
    elif state["query_type"] == "fee":
        return "fee_rag"
    else:
        return "general"

def academic_rag_node(state:State)->dict:
    """Retrieves relevant chunks from the Academics Handbook."""
    last_user_messsage = state["message"][-1].content
    docs = acedemic_retriever.invoke(last_user_messsage)
    context_text = "\n\n".join([doc.page_content for doc in docs])
    return {"retrieved_context":context_text}

def general_node(state: State) -> dict:
    """Bypasses vector search completely."""
    return {"retrieved_context": "NO_RETRIEVAL_NEEDED"}
```

> **The router returns a node name.** Each retrieval node searches its own PDF. The `general` node skips the search and leaves a marker: `NO_RETRIEVAL_NEEDED`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 6. Build It: One Response Node

All routes meet in one node that writes the answer.

```text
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
```

> **One node, two prompts.** If the marker is there, it chats. Otherwise it answers from the retrieved context. `programme` is in the state, so the answer fits a BCA, BBA or B.Com student. `02_conditional_rag_memory.py` is the same graph with a checkpointer added (see the Memory lesson), so the bot also remembers the chat.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 7. Run It: Three Questions, Three Paths

We ask three kinds of questions and watch which route each one takes.

```text
result = app.invoke({
    "programme": student_programme,
    "message": [("human", user_query)]
})
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

LangGraph docs

[Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).
