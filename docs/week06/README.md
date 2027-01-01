# Week 06: Intelligent Systems Integration and Secure Development

## Run
    python -m pip install -r requirements-dev.txt
    python -m scripts.setup_env
    python -m uvicorn app.main:app --reload
Open http://127.0.0.1:8000 (API docs: /docs). Register, then log in.

To give an account the reviewer role:

    python -m scripts.make_reviewer you@example.com

## Test
    python -m pytest

## What was added
- The Week 05 model is loaded once at startup and suggests a category. A person chooses it.
- TF-IDF similarity lists related issues. Only a reviewer can mark a duplicate.
- Accounts with Argon2id password hashes and signed tokens (HttpOnly, SameSite=Lax cookie).
- 401 without login, 403 without permission.
- Input validation, safe validation errors, security headers, secrets in `.env`.

## API changes since Week 03
`POST /users` became `POST /auth/register`. `reporter_id` comes from the login.
All issue routes need a login. The database is now `devinsight_v6.db`.

## Duplicate threshold
`python -m ml.evaluate_similarity` on 20 hand-written pairs
(`ml/duplicate_pairs.csv`, written with AI assistance). Best F1 was at 0.10
(precision 0.625, recall 1.000). The set is very small, so the number is only a
starting point and a person always decides.

## Known limits
- Logout removes the cookie but does not cancel an already issued token (valid 120 minutes).
- Login attempts are not limited.
- Anyone can register.
- The classifier is weak (test accuracy 0.417, see `ml/README.md`).
- This is a compact version built on this project, not the four-branch reference workflow.
