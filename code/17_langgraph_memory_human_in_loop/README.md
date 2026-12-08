# Langgraph Memory Human In Loop

Lessons that use this code:

- [Memory](https://genai-notes.vercel.app/memory/)
- [Human-in-the-Loop](https://genai-notes.vercel.app/human-in-the-loop/)
- [Conditional RAG](https://genai-notes.vercel.app/conditional-rag/)

## Files

| File | What it is |
|---|---|
| `01_chatbot_memory.py` | Chatbot memory |
| `02_conditional_rag_memory.py` | Conditional rag memory |
| `03_human_in_loop.py` | Human in loop |
| `04_saver_memory.py` | Saver memory |
| `05_saver_sqlite.py` | Saver sqlite |
| `06_saver_postgres.py` | Saver postgres |
| `07_saver_mongodb.py` | Saver mongodb |
| `data/academics_handbook.pdf` | Sample data used by the code |
| `data/fee_structure.pdf` | Sample data used by the code |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_chatbot_memory.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
