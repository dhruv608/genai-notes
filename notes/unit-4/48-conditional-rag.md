# Conditional RAG

> Unit 4 · Workflows with LangGraph · Lesson 12  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/conditional-rag/)

## The Problem: One Search Does Not Fit All

Different questions live in different documents.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## The Idea: Classify, Retrieve, Answer

> **Definition.** **Conditional RAG** means a classifier picks the route first, and only that route searches its document.

> **Only one retrieval node runs.** The classifier writes `query_type` into the state. A router function reads it. The chosen node fills `retrieved_context`, and one `response` node writes the answer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## The Classifier Node

The first node reads the question and picks one of three labels.

```text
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
```

> **The model returns one word.** The code turns any reply into one of three clean labels, so the router never gets a surprise.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

## The Router and the Retrieval Nodes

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

## One Response Node, Two Prompts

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

LangGraph docs

[Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/conditional-rag/).
