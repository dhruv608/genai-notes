# Langgraph Parallel Reducers

Lessons that use this code:

- [Parallel Workflow](https://genai-notes.vercel.app/parallel-workflow/)

## Files

| File | What it is |
|---|---|
| `00_reducer_basics.py` | Reducer basics |
| `01_parallel.py` | Parallel |
| `01_parallel_reducers.py` | Parallel reducers |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 00_reducer_basics.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
