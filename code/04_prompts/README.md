# Prompts

Lessons that use this code:

- [What is a Prompt?](https://genai-notes.vercel.app/what-is-a-prompt/)

## Files

| File | What it is |
|---|---|
| `prompts.py` | Prompts |
| `07_multiple_variables_prompt.py` | Multiple variables prompt |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python prompts.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `MISTRAL_API_KEY` | https://console.mistral.ai/api-keys |
| `GOOGLE_API_KEY` | https://aistudio.google.com/apikey |
