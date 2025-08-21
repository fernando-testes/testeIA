# Medical Record App (FastAPI)

Simple FastAPI application to store and manage medical records (patients, encounters, medications, allergies, notes) with JWT authentication.

## Features

- JWT-based auth (register/login)
- Patients CRUD
- Medical record sub-resources: encounters, medications, allergies, notes
- SQLite storage via SQLModel/SQLAlchemy
- Auto-generated API docs at `/docs`

## Quickstart

1. Create and activate a virtualenv (optional)
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

4. Visit the API docs: `http://localhost:8000/docs`

## Environment

Adjust settings in `app/core/config.py` or set env vars:

- `SECRET_KEY` (required for JWT)
- `ACCESS_TOKEN_EXPIRE_MINUTES` (default 60)
- `DATABASE_URL` (default `sqlite:///./data/app.db`)

## Minimal UI

Visit `http://localhost:8000/` for a minimal HTML landing page linking to docs.

