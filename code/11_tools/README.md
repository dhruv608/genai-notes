# Tools

Lessons that use this code:

- [Why Tools?](https://genai-notes.vercel.app/why-tools/)
- [Crypto Price Project](https://genai-notes.vercel.app/crypto-price-project/)

## Files

| File | What it is |
|---|---|
| `01_tool_calling.py` | Tool calling |
| `01_tool_calling_chatbot.py` | Tool calling chatbot |
| `02_tool_calling_tavily.py` | Tool calling tavily |
| `03_crypto_price_tool.py` | Crypto price tool |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_tool_calling.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
| `TAVILY_API_KEY` | https://app.tavily.com |
