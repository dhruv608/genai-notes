# Structured Output

Lessons that use this code:

- [Output Parsers](https://genai-notes.vercel.app/output-parsers/)

## Files

| File | What it is |
|---|---|
| `01_output_parsers.py` | Output parsers |
| `02_pydantic.py` | Pydantic |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_output_parsers.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `MISTRAL_API_KEY` | https://console.mistral.ai/api-keys |
| `GOOGLE_API_KEY` | https://aistudio.google.com/apikey |
