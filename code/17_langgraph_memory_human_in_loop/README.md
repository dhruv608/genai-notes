# Langgraph Memory Human In Loop

Lessons that use this code:

- [Memory in LangGraph](https://genai-notes.vercel.app/memory-in-langgraph/)
- [Human-in-the-Loop](https://genai-notes.vercel.app/human-in-the-loop/)
- [Conditional RAG](https://genai-notes.vercel.app/conditional-rag/)

## Files

| File | What it is |
|---|---|
| `00_manual_memory.py` | Manual memory |
| `01_chatbot_memory.py` | Chatbot memory |
| `02_conditional_rag_memory.py` | Conditional rag memory |
| `03_human_in_loop.py` | Human in loop |
| `data/academics_handbook.pdf` | Sample data used by the code |
| `data/fee_structure.pdf` | Sample data used by the code |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 00_manual_memory.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
