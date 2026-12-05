# Chains Runnables

Lessons that use this code:

- [The Story of Chains](https://genai-notes.vercel.app/the-story-of-chains/)
- [Common Runnables](https://genai-notes.vercel.app/common-runnables/)

## Files

| File | What it is |
|---|---|
| `01_legacy_chains.py` | Legacy chains |
| `02_lcel_runnables_basic.py` | Lcel runnables basic |
| `03_runnables.py` | Runnables |
| `04_custom_runnables.py` | Custom runnables |
| `05_parallel_and_passthrough.py` | Parallel and passthrough |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_legacy_chains.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `MISTRAL_API_KEY` | https://console.mistral.ai/api-keys |
