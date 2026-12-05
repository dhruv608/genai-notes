# Chat History

Lessons that use this code:

- [Chat History](https://genai-notes.vercel.app/chat-history/)

## Files

| File | What it is |
|---|---|
| `chat_history.py` | Chat history |
| `chat_history_placeholder.py` | Chat history placeholder |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python chat_history.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `MISTRAL_API_KEY` | https://console.mistral.ai/api-keys |
| `GOOGLE_API_KEY` | https://aistudio.google.com/apikey |
