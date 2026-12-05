# Graph RAG

## Files

| File | What it is |
|---|---|
| `01_graph_rag_basic.py` | Graph rag basic |
| `02_graph_rag_guardrails.py` | Graph rag guardrails |
| `03_graph_rag_ui.py` | Graph rag ui |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env     # macOS/Linux: cp .env.example .env
python 01_graph_rag_basic.py
```

## Keys

Put your keys in a `.env` file next to the code. Never commit it.

| Name | Get it here |
|---|---|
| `GOOGLE_API_KEY` | https://aistudio.google.com/apikey |
| `PINECONE_API_KEY` | https://app.pinecone.io |
| `NEO4J_URI` | https://neo4j.com/cloud/platform/aura-graph-database/ |
| `PINECONE_INDEX_NAME` | your own account for this service |
| `NEO4J_USERNAME` | your own account for this service |
| `NEO4J_PASSWORD` | your own account for this service |
| `NEO4J_DATABASE` | your own account for this service |

> `wiki_movie_plots_deduped.csv` is too big for GitHub. Download the *Wikipedia Movie Plots* dataset (Kaggle) and save it here as `wiki_movie_plots_deduped.csv`.
