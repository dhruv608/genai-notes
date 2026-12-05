# RAG Embeddings Vectorstore

Lessons that use this code:

- [Store and Search](https://genai-notes.vercel.app/store-and-search/)
- [Build a RAG App](https://genai-notes.vercel.app/build-a-rag-app/)
- [Free RAG with Hugging Face](https://genai-notes.vercel.app/free-rag-with-hugging-face/)

## Files

| File | What it is |
|---|---|
| `01_simple_rag.py` | Simple rag |
| `02_simple_rag_pinecone.py` | Simple rag pinecone |
| `03_simple_rag_huggingface.py` | Simple rag huggingface |
| `04_chat_with_history_rag.py` | Chat with history rag |
| `data/iitd_ug_rules.pdf` | Sample data used by the code |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_simple_rag.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
| `GOOGLE_API_KEY` | https://aistudio.google.com/apikey |
| `PINECONE_API_KEY` | https://app.pinecone.io |
| `PINECONE_INDEX_NAME` | your own account for this service |
