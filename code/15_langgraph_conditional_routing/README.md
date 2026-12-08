# Langgraph Conditional Routing

## Files

| File | What it is |
|---|---|
| `01_conditional_rag.py` | Conditional rag |
| `data/academics_handbook.pdf` | Sample data used by the code |
| `data/fee_structure.pdf` | Sample data used by the code |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_conditional_rag.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
