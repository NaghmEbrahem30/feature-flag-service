# Feature Flag Service

Backend service for managing runtime feature flags with percentage rollouts.

## Highlights

- Clean REST API for flag CRUD
- Deterministic rollout per user key
- In-memory store with simple design for extension
- Unit and API tests
- Docker and CI setup

## Endpoints

- `POST /flags` - create or update a flag
- `GET /flags/{flag_key}/evaluate?user_id=...` - evaluate user eligibility
- `GET /flags` - list all flags

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Tests

```bash
pytest -q
```
