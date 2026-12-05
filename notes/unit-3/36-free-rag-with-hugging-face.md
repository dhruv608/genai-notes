# Free RAG with Hugging Face

> Unit 3 · Chat with Your Data (RAG) · Lesson 11  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/free-rag-with-hugging-face/)

## What Is Hugging Face?

Hugging Face is a website where people share AI models. We use it to get a free embedding model that runs on our own computer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## Gemini or Hugging Face

Both turn text into numbers. The difference is where the work happens, and what we need to start.

|  | Gemini | Hugging Face |
|---|---|---|
| **Needs a key?** | Yes, a free key from Google AI Studio | No |
| **Needs internet?** | Every time we run the code | To download the model, one time. Later runs only check for a new version |
| **Speed limit?** | 100 requests per minute on the free key | None |
| **Time for the 190 chunks** | About 3 minutes, because we wait 1 minute between batches | 23 seconds |
| **Where the work happens** | On Google's computer | On our own computer |
| **Set up** | Get a key, put it in `.env` | Install two packages, wait for a 92 MB download |
| **Pick it when** | We want the easiest start and have a key | We want no key and no limit, for example in a class |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## Set Up

Four steps. Do them inside the virtual environment.

| Step | What to do |
|---|---|
| 1 | Turn on the virtual environment: `.venv\Scripts\Activate.ps1` |
| 2 | Install both packages: `pip install langchain-huggingface sentence-transformers` |
| 3 | Change two lines in the code: the import and the embedding model (see the code at the end) |
| 4 | Delete the old `chroma_db` folder, because the vector size is new |

> **Two packages, two jobs.** `langchain-huggingface` connects LangChain to Hugging Face. `sentence-transformers` loads the model and turns text into numbers. Without it the model file has nothing to run it. In a RAG app, this is what turns each chunk and the question into vectors, so Chroma can find the chunk with the closest meaning.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## The First Run

The code is the same as the Chroma app. Only the embedding model changes.

> **The model downloads by itself.** On the first run, `HuggingFaceEmbeddings` downloads [`all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) (about 92 MB). Wait a little. The next runs use the saved copy and do not download it again.

> **Where it is saved.** In the `.cache/huggingface` folder of the user, for the whole computer. It is not inside the project or the virtual environment, so a new project does not download it again.

> **Some warnings are normal.** A warning about symlinks, or about `HF_TOKEN`, may show. Both are harmless. `Loading weights: 100%` is not a download. It is the saved model opening, and it happens on every run.

> **Real run:** 190 chunks of the IIT Delhi PDF were embedded in 23 seconds, with no limit error. The question about the I grade found the right chunk: at least 75% attendance.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## Try Other Models

Change only the model name. Each model has its own vector size, so each gets its own folder.

| Model name | Download | Vector size | Note |
|---|---|---|---|
| `sentence-transformers/all-MiniLM-L6-v2` | 92 MB | 384 | Small and fast. English. Used in this lesson. |
| `BAAI/bge-small-en-v1.5` | 133 MB | 384 | Small. English. Made for search. |
| `sentence-transformers/all-mpnet-base-v2` | 438 MB | 768 | Bigger and slower. English. |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | 471 MB | 384 | Many languages, Hindi too. |

> **To try one,** change only the name in `model_name` and use a new folder name, for example `chroma_db_bge`. Each model downloads once.

> **One Chroma collection holds one vector size.** Gemini makes 3072 numbers, this model makes 384. The Hugging Face code saves to `chroma_db_hf`, so it never mixes with the Gemini one.

> **More models:** pick any other embedding model on [huggingface.co/models](https://huggingface.co/models?pipeline_tag=sentence-similarity). Put its name in `model_name`. Its vector size may differ, so use a new folder.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

## If You See an Error

Three errors you may meet, and the fix for each.

| Error | Why | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'sentence_transformers'` | Only one package was installed. | `pip install sentence-transformers` |
| The same error, but the install said it worked | The virtual environment was not on. | Turn it on, then install again. The prompt shows `(practice)` when it is on. |
| Dimension error from Chroma | The old `chroma_db` has vectors of another size. | Delete the `chroma_db` folder, or use a new folder. |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/free-rag-with-hugging-face/).
