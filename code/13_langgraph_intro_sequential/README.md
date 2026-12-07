# Langgraph Intro Sequential

Lessons that use this code:

- [What Is State?](https://genai-notes.vercel.app/what-is-state/)
- [Building a Graph](https://genai-notes.vercel.app/building-a-graph/)
- [Sequential Workflow](https://genai-notes.vercel.app/sequential-workflow/)

## Files

| File | What it is |
|---|---|
| `00_hello_graph.py` | Hello graph |
| `01_states.py` | States |
| `02_sequential.py` | Sequential |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 00_hello_graph.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
