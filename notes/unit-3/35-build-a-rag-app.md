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
GOOGLE_API_KEY=your-google-key-here
GROQ_API_KEY=your-groq-key-here
```

> **Install everything once.** The app uses a few packages. Each one does a different job.

> **The keys go in .env.** Use your own keys. Never put them in the code, and never upload this file.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Load and Split

The first two steps. You have seen both: the document loaders and the text splitters.

> **The loader** reads the PDF and gives one Document for each page.

> **The splitter** cuts the Documents into chunks of up to 500 characters, with an overlap of 50.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Embed and Store

Each chunk becomes a vector, and the vectors are saved in a vector store. This app uses Chroma.

> **embeddingModel** turns text into a vector. This is the model that embeds every chunk.

> **Chroma.from_documents** embeds all the chunks and saves them with their vectors.

> **persist_directory** is the folder where the database is saved. **collection_name** is the name of this collection inside Chroma.

> **The same embedding model is used later to embed the question.** Only then can the question and the chunks be compared.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## First Run and Next Run

Building the knowledge base takes time and costs embedding calls. So the app does it only once.

> **To build the database again,** delete the folder.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Retrieve the Closest Chunks

The question is turned into a vector, and the store returns the chunks that are closest to it.

> **similarity_search** embeds the question and compares it with the stored vectors. It returns the **k** closest chunks. Here `k=3`, so three chunks come back.

> **context_text** joins the text of those chunks into one block.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Augment and Generate

The chunks and the question go into a prompt, and the LLM answers from them.

> **The system message is the key.** It tells the LLM to answer only from the context. If the answer is not there, the LLM says so, and does not guess.

> **The chain** is the prompt, then the model, then the parser. You built chains like this in the LCEL lessons.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Things to Try

Run the app and change one thing at a time.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Free Embeddings with Hugging Face

Hugging Face gives free embedding models that run on our own computer. No key and no limit.

|  | Gemini | Hugging Face |
|---|---|---|
| Key | Free key from Google AI Studio | No key |
| Limit | 100 requests per minute | No limit |
| Runs on | Google server | Our own computer |
| Internet | Every run | Only for the first download |
| Vector size | 3072 numbers | 384 numbers |

> **Install inside the virtual environment.** Turn it on first, then install both packages: `.venv\Scripts\Activate.ps1`, then `pip install langchain-huggingface sentence-transformers`. The packages live in the environment. The model is saved once for the whole computer.

> **The model downloads by itself.** On the first run, `HuggingFaceEmbeddings` downloads `all-MiniLM-L6-v2` (about 92 MB) and keeps it in the `.cache/huggingface` folder of the user. The next runs use the saved copy.

> **A new vector size needs a new folder.** One Chroma collection holds one vector size. The Hugging Face code saves to `chroma_db_hf`, so it never mixes with the Gemini one.

> **Real run:** 190 chunks of the IIT Delhi PDF were embedded in 23 seconds, with no limit error. More models: [huggingface.co/models](https://huggingface.co/models?pipeline_tag=sentence-similarity).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

## Other Embedding Models and Vector Stores

Chroma and Gemini are one choice. These are others.

| Embedding model | Package | Note |
|---|---|---|
| gemini-embedding-001 | `langchain-google-genai` | free tier, with a free key from Google AI Studio. Makes vectors of 3072 numbers. |
| sentence-transformers/all-MiniLM-L6-v2 | `langchain-huggingface` | free, runs on your own computer |

| Vector store | Package | Note |
|---|---|---|
| Chroma | `langchain-chroma` | saves to a local folder |
| FAISS | `faiss-cpu` | fast, in memory |
| Pinecone, Qdrant, Weaviate | their own packages | in the cloud, for production |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/build-a-rag-app/).
