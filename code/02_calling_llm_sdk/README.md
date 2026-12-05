# Calling LLM SDK

Lessons that use this code:

- [Calling Your First LLM](https://genai-notes.vercel.app/calling-your-first-llm/)

## Files

| File | What it is |
|---|---|
| `callinggemini.py` | Callinggemini |
| `callinggroq.py` | Callinggroq |
| `callingmistral.py` | Callingmistral |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python callinggemini.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
| `MISTRAL_API_KEY` | https://console.mistral.ai/api-keys |
| `GOOGLE_API_KEY` | https://aistudio.google.com/apikey |
