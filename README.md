# auth-api

Simple FastAPI authentication example with bcrypt hashing and JWTs.

## Features
- Register and login endpoints
- Password hashing with `passlib` + `bcrypt`
- JWT access token generation

## Setup

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Run the app:

```bash
python -m uvicorn main:app --reload
```

## Notes
- Add `.venv/` and other transient files to `.gitignore` (already included).
- Seeded user credentials are in `fake_db.py` for demo only; do not use in production.
