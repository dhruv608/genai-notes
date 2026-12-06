# Langgraph Orchestrator Worker

Lessons that use this code:

- [Orchestrator-Worker](https://genai-notes.vercel.app/orchestrator-worker/)

## Files

| File | What it is |
|---|---|
| `01_orchestrator_worker.py` | Orchestrator worker |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_orchestrator_worker.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
