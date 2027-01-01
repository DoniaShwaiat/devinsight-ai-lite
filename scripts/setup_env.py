"""Create .env with a new secret key. The key is never printed."""
import secrets
from app.config import ENV_FILE

if ENV_FILE.exists():
    print(".env already exists, nothing changed.")
else:
    ENV_FILE.write_text(f"SECRET_KEY={secrets.token_urlsafe(48)}\n", encoding="utf-8")
    print(".env created.")
