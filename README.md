# Mini Cockpit

A small full-stack project that mirrors the shape of a financial advisor dashboard:
raw trade data is cleaned, stored, served through an API and shown in a React UI.

I built it in a few days to learn how a complete system fits together:
data pipeline, SQL, a typed Python API and a React frontend.

## Architecture

```
trades.csv -> pandas cleaning -> SQLite -> FastAPI -> React (TypeScript)
```

| Layer | Tech | Code |
|---|---|---|
| Data pipeline | Python, pandas | `backend/pipeline.py`, `backend/load_db.py` |
| Data model | SQL (SQLite) | `backend/queries.sql` |
| API | FastAPI, Pydantic | `backend/main.py` |
| Tests | pytest | `tests/test_api.py` |
| Frontend | React, TypeScript, Vite | `frontend/src/App.tsx` |

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python backend/load_db.py
uvicorn backend.main:app --reload
```

In a second terminal:

```bash
cd frontend && npm install && npm run dev
```

Open http://localhost:5173. Run the tests with `python -m pytest`.

## What the pipeline fixes

The sample data is deliberately messy: a duplicate trade, a `$` sign in a price,
inconsistent ticker case, and a missing price.


## Known limitations and next steps

- Clients are identified by name; a real system would use ids.
- Net invested is money in and out, not market value (no live prices).
- Tests read the real database; a separate test database would be better.
- Not yet done: Docker, Postgres, a chart, and an AI summary endpoint.