# Build a RAG App

> Unit 3 · Chat with Your Data (RAG) · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/build-a-rag-app/)

## The RAG App: Two Parts

A RAG app has two parts. The first builds the knowledge base, once. The second answers a question, every time.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Packages and Install

This app needs a few packages and two keys. Install them first.

| Job | Package | Note |
|---|---|---|
| Load the PDF | `langchain-community` and `pypdf` | the loader class, and the package that reads PDFs |
| Split the text | `langchain-text-splitters` | the splitter classes |
| Embed (make vectors) | `langchain-google-genai` | Gemini embeddings. Free tier, with a free key from Google AI Studio |
| Store the vectors | `langchain-chroma` | Chroma, saved in a local folder |
| Chat model | `langchain-groq` | for `init_chat_model` with a Groq model. Free key from Groq |
| Read the keys | `python-dotenv` | loads the keys from the `.env` file |

```text
pip install langchain langchain-community langchain-text-splitters langchain-google-genai langchain-chroma langchain-groq pypdf python-dotenv
```

```text
GOOGLE_API_KEY=your-google-key-here
GROQ_API_KEY=your-groq-key-here
```

> **Install everything once.** The app uses a few packages. Each one does a different job.

> **The keys go in .env.** Use your own keys. Never put them in the code, and never upload this file.

> **Another provider?** Only the provider package and the model name change. For example, `langchain-mistralai` for Mistral. The rest of the code stays the same.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Load and Split

The first two steps. You have seen both: the document loaders and the text splitters.

```text
loader = PyPDFLoader("location of the PDF")
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
doc_chunks = splitter.split_documents(docs)
```

> **The loader** reads the PDF and gives one Document for each page.

> **The splitter** cuts the Documents into chunks of up to 500 characters, with an overlap of 50.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Embed and Store

Each chunk becomes a vector, and the vectors are saved in a vector store. This app uses Chroma.

```text
DB_DIR = "./chroma_db"
COLLECTION_NAME = "rag_knowledge"

embeddingModel = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector_store = Chroma.from_documents(
    documents=doc_chunks,
    embedding=embeddingModel,
    persist_directory=DB_DIR,
    collection_name=COLLECTION_NAME,
)
```

> **embeddingModel** turns text into a vector. This is the model that embeds every chunk.

> **Chroma.from_documents** embeds all the chunks and saves them with their vectors.

> **persist_directory** is the folder where the database is saved. **collection_name** is the name of this collection inside Chroma.

> **The same embedding model is used later to embed the question.** Only then can the question and the chunks be compared.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## First Run and Next Run

Building the knowledge base takes time and costs embedding calls. So the app does it only once.

```text
if not os.path.exists(DB_DIR):
    # first run: load, split, embed and store
    ...
else:
    vector_store = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embeddingModel,
        collection_name=COLLECTION_NAME,
    )
```

> **To build the database again,** delete the folder.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Retrieve the Closest Chunks

The question is turned into a vector, and the store returns the chunks that are closest to it.

```text
user_question = "what is main advantage of Retrieval-Augmented Generation?"
retrieved_docs= vector_store.similarity_search(query=user_question,k=3)
context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])
```

> **similarity_search** embeds the question and compares it with the stored vectors. It returns the **k** closest chunks. Here `k=3`, so three chunks come back.

> **context_text** joins the text of those chunks into one block.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Augment and Generate

The chunks and the question go into a prompt, and the LLM answers from them.

```text
model = init_chat_model("groq:openai/gpt-oss-20b")
rag_chain = rag_prompt | model | StrOutputParser()
response = rag_chain.invoke({"context":context_text , "question":user_question})
print(response)
```

> **The system message is the key.** It tells the LLM to answer only from the context. If the answer is not there, the LLM says so, and does not guess.

> **The chain** is the prompt, then the model, then the parser. You built chains like this in the LCEL lessons.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Things to Try

Run the app and change one thing at a time.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Other Embedding Models and Vector Stores

Chroma and Gemini are one choice. These are others.

| Embedding model | Package | Note |
|---|---|---|
| gemini-embedding-001 | `langchain-google-genai` | free tier, with a free key from Google AI Studio. Makes vectors of 3072 numbers. |
| mistral-embed | `langchain-mistralai` | works only if your plan includes API use. On the free plan, the API can give an error (402). Check your plan on the Mistral site. Makes vectors of 1024 numbers. |
| sentence-transformers/all-MiniLM-L6-v2 | `langchain-huggingface` | free, runs on your own computer |

| Vector store | Package | Note |
|---|---|---|
| Chroma | `langchain-chroma` | saves to a local folder |
| FAISS | `faiss-cpu` | fast, in memory |
| Pinecone, Qdrant, Weaviate | their own packages | in the cloud, for production |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).
