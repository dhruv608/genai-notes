# Free RAG with Hugging Face

> Unit 3 · Chat with Your Data (RAG) · Lesson 11  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/free-rag-with-hugging-face/)

## What Is Hugging Face?

Hugging Face is a website where people share AI models. We use it to get a free embedding model that runs on our own computer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## Gemini or Hugging Face

Both make vectors from text. The difference is where the model runs.

|  | Gemini | Hugging Face |
|---|---|---|
| Key | Free key from Google AI Studio | No key |
| Limit | 100 requests per minute | No limit |
| Runs on | Google server | Our own computer |
| Internet | Every run | Only for the first download |
| Vector size | 3072 numbers | 384 numbers |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## Set Up

Four steps. Do them inside the virtual environment.

| Step | What to do |
|---|---|
| 1 | Turn on the virtual environment: `.venv\Scripts\Activate.ps1` |
| 2 | Install both packages: `pip install langchain-huggingface sentence-transformers` |
| 3 | Change two lines in the code: the import and the embedding model (see the code at the end) |
| 4 | Delete the old `chroma_db` folder, because the vector size is new |

> **Two packages, two jobs.** `langchain-huggingface` connects LangChain to Hugging Face. `sentence-transformers` loads and runs the model.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## The First Run

The code is the same as the Chroma app. Only the embedding model changes.

> **The model downloads by itself.** On the first run, `HuggingFaceEmbeddings` downloads `all-MiniLM-L6-v2` (about 92 MB). Wait a little. The next runs use the saved copy and need no internet.

> **Where it is saved.** In the `.cache/huggingface` folder of the user, for the whole computer. It is not inside the project or the virtual environment, so a new project does not download it again.

> **A warning about symlinks may show on Windows.** It is harmless. Ignore it.

> **Real run:** 190 chunks of the IIT Delhi PDF were embedded in 23 seconds, with no limit error. The question about the I grade found the right chunk: at least 75% attendance.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## One Vector Size Per Folder

A new model can mean a new vector size.

> **One Chroma collection holds one vector size.** Gemini makes 3072 numbers, this model makes 384. The Hugging Face code saves to `chroma_db_hf`, so it never mixes with the Gemini one.

> **More models:** pick any other embedding model on [huggingface.co/models](https://huggingface.co/models?pipeline_tag=sentence-similarity). Put its name in `model_name`. Its vector size may differ, so use a new folder.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).
