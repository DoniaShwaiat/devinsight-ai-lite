# Week 07: Testing and Free Deployment

## Tests
    python -m pip install -r requirements-dev.txt
    python -m pytest -v

Tests use a temporary SQLite database and a test-only secret key. They need no
production credentials. The model is the committed `ml/model.joblib`.
They cover a normal workflow, invalid input, denied access and `/health`.

GitHub Actions (`.github/workflows/tests.yml`) runs them on every push and pull request.

## Deploy

### Neon (database)
1. Create a free project at neon.tech (no payment method).
2. Copy the connection string (`postgresql://...?sslmode=require`).

The tables are created automatically when the application starts.

### Render (application)
New > Web Service > connect this repository.

| Setting | Value |
|---|---|
| Branch | main |
| Runtime | Python 3 |
| Build command | `pip install -r requirements.txt` |
| Start command | `uvicorn app.main:app --host 0.0.0.0 --port $PORT --forwarded-allow-ips='*'` |
| Instance type | Free |
| Health check path | `/health` |

Environment variables (set in Render only, never commit them):
- `DATABASE_URL`: the Neon connection string
- `SECRET_KEY`: output of `python -c "import secrets; print(secrets.token_urlsafe(48))"`

## Health and logs
`GET /health` returns the database and model status (503 if the database is unreachable).
Logs are in the Render dashboard under **Logs**.

## Cold start
A Render Free service spins down after 15 minutes without traffic. The next
request takes about one minute. Local files are lost, so all records are in Neon.

## Evidence
- Public URL: TODO
- GitHub Actions run: TODO
- Opened on a second device: TODO
- Record created before redeploy (id, title, date): TODO
- Same record after redeploy (screenshot): TODO
- `/health` response and Render log (screenshots): TODO
- Measured cold-start time: TODO
