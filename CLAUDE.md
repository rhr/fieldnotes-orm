# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Start the API (conda environment: fnrest)
conda run -n fnrest uvicorn main:app --reload

# Install / sync dependencies
conda env update -f environment.yml

# Quick smoke test (server must be running on port 8000)
curl http://localhost:8000/expeditions
curl http://localhost:8000/specimens/42
curl -X POST http://localhost:8000/specimens \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"collector_number":"TEST-1"}'
```

## Architecture

FastAPI app over a remote MySQL database (`fieldnotestest` on `oneil.fieldmuseum.org`). Three resources — **specimen**, **locality**, **expedition** — map directly to existing tables; no migrations are managed here.

| File | Purpose |
|---|---|
| `main.py` | App factory, CORS middleware, router mounts |
| `database.py` | SQLAlchemy engine + `get_db` session dependency (reads `.env`) |
| `models.py` | ORM models for `Specimen`, `Locality`, `Expedition`; `Specimen` has lazy relationships to the other two |
| `schemas.py` | Pydantic v2 models: `*Create`, `*Update` (all-optional), `*Read`; `SpecimenDetail` nests `LocalityRead` and `ExpeditionRead`; `Paginated[T]` wraps list responses |
| `auth.py` | `require_api_key` FastAPI dependency — checks `X-API-Key` header against `API_KEY` env var |
| `routers/` | One file per resource; GET endpoints are public, POST/PUT/DELETE require `Depends(require_api_key)` |

## Key conventions

- **Pagination**: all list endpoints accept `page` (default 1) and `limit` (default 50, max 200); responses are `{"total", "page", "limit", "items"}`.
- **Partial updates**: `PUT` uses `model_dump(exclude_unset=True)` so only provided fields are written.
- **Nested detail**: `GET /specimens/{id}` uses `joinedload` to return the full locality and expedition objects inline; list endpoints return `SpecimenSummary` (no nesting).
- **Sub-routes**: `GET /localities/{id}/specimens` and `GET /expeditions/{id}/specimens` return paginated `SpecimenSummary` lists.
- **Auth**: `API_KEY` is set in `.env` (default `changeme` — change before any real use). Missing or wrong key returns 4xx.

## Database

- Connection details in `.env` (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`).
- The three tables are pre-existing; the ORM models reflect them as-is. There are no FK constraints in MySQL, but `Specimen.locality_id` → `locality.locality_id` and `Specimen.expedition_id` → `expedition.expedition_id` are the logical joins.
- `mtime` on `specimen` is managed by MySQL (`ON UPDATE CURRENT_TIMESTAMP`); it is not included in Create/Update schemas.
