# Langgraph Agent Streaming

Lessons that use this code:

- [Agents](https://genai-notes.vercel.app/agents/)
- [Streaming](https://genai-notes.vercel.app/streaming/)

## Files

| File | What it is |
|---|---|
| `01_agent.py` | Agent |
| `02_streaming.py` | Streaming |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_agent.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
