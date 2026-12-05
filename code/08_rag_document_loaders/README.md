# RAG Document Loaders

Lessons that use this code:

- [Document Loaders](https://genai-notes.vercel.app/document-loaders/)
- [Web Loaders](https://genai-notes.vercel.app/web-loaders/)

## Files

| File | What it is |
|---|---|
| `01_text_loader.py` | Text loader |
| `02_pdf_loader.py` | Pdf loader |
| `03_web_loaders.py` | Web loaders |
| `data/iitd_ug_rules.pdf` | Sample data used by the code |
| `data/sample_notes.txt` | Sample data used by the code |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_text_loader.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys |
