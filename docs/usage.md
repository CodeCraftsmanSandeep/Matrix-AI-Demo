# Usage

## Streamlit

```bash
make setup
source .venv/bin/activate
cp .env.example .env
# add GROQ_API_KEY
make run
```

Then either upload 1 to 5 `.txt` files or click **Load sample companies**.

## CLI

```bash
matrix-ai "Compare revenue, margins, funding, and unique metrics."
matrix-ai "Which company looks most cash efficient?" --docs Sample-data/Example1 --csv out.csv
```

## Sample pack

`Sample-data/Example1` contains four short company notes:

- Deltacore Analytics
- Kronex InfraTech
- Noventa Green Energy
- Virexa Biopharma

Each note includes shared financial facts and one metric the others do not track. That makes the **What is missing?** column useful.
