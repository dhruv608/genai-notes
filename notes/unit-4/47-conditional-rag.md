# Conditional RAG

> Unit 4 · Workflows with LangGraph · Lesson 11  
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
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 4. Build It: State and Classifier

The state carries the data. The first node reads the question and picks one of three labels.

```text
class State(TypedDict):
    programme :str
    messages:Annotated[list,add_messages]
    query_type: str
    retrieved_context:str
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
    last_user_message = state["messages"][-1].content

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
def router_query(state:State)->str:
    if state["query_type"] =="academic":
        return "academic_rag"
    elif state["query_type"] =="fee":
        return "fee_rag"
    else:
        return "general"

def academic_rag_node(state:State) -> dict:
    """Direct similarity search on academic database."""
    last_message = state["messages"][-1].content
    docs = academic_db.similarity_search(query=last_message,k=4)
    context_text = "\n\n".join([doc.page_content for doc in docs])
    return {"retrieved_context":context_text}
```

```text
def general_node(state: State) -> dict:
    """Bypasses database search for greetings and casual talk."""
    return {"retrieved_context": "NO_RETRIEVAL_NEEDED"}
```

> **The router returns a node name.** The fee node looks the same as the academic one, with `fee_db` instead. The marker `NO_RETRIEVAL_NEEDED` tells the response node there is nothing to look up.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 6. Build It: One Response Node

All routes meet in one node that writes the answer.

```text
rag_response_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful college assistant assisting a {programme} student.
Use the official context below to answer accurately. Highlight details for {programme}.
If not found in context, politely say it's not in the documents.
Context:
{context}"""),
    MessagesPlaceholder(variable_name="messages")
])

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
```

> **One node, two prompts.** If the marker is there, it chats. Otherwise it answers from the retrieved context. `programme` is in the state, so the answer fits a BCA, BBA or B.Com student.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 7. Add Memory

The bot should remember the chat, so follow-up questions work.

```text
"""Same routing graph as the conditional topic + MemorySaver: follow-up questions now work"""
memory = MemorySaver()

app = workflow.compile(checkpointer=memory)

student_progamme = "BCA"

config = {"configurable":{"thread_id":"dhruv_session_1"}}
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## 8. Run It: Questions in One Thread

We ask questions in one thread and watch which route each one takes.

```text
result = app.invoke({
    "programme" : student_progamme,
    "messages":[("human",user_input)]
},config=config)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

LangGraph docs

[Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).
