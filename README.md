# QueryPilot — Read-only SQL analytics

## Live demos

- [Railway](https://querypilot-production-f23ded4a.up.railway.app) — latest independent build succeeded.
- [Render](https://madhu-querypilot-v2.onrender.com) — configured independent service; check build status before use.


Independent portfolio application with original responsive HTML/CSS/JavaScript interface.

## Stack
Python FastAPI · SQLite

## Version 2 features
Sample sales schema, five preset SQL queries, read-only authorizer, elapsed time, result charts, CSV, local query history and saved snippets.

## Design comparison
[Metabase SQL editor, saved questions and snippets](https://www.metabase.com/docs/latest/questions/native-editor/writing-sql). Independent academic demo, not copied proprietary code.

## Limitations
External database connectors, team sharing, semantic layer and hosted LLM generation are not implemented/verified. Synthetic data only.

## Run locally
```sh
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8080
```
Open http://localhost:8080; API docs /docs.

Optional model generation requires private server variables LLM_API_KEY, LLM_MODEL, LLM_ACCESS_TOKEN and optional LLM_BASE_URL. Do not commit credentials.

## Deployment
Build Dockerfile at repo root; /health check. See VALIDATION.md.
