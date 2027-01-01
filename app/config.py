import os
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


def load_env():
    """Read KEY=value lines from .env without overriding real variables."""
    if not ENV_FILE.exists():
        return
    for line in ENV_FILE.read_text(encoding="utf-8-sig").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


load_env()
TOKEN_MINUTES = 120
DUPLICATE_MIN_SCORE = float(os.getenv("DUPLICATE_MIN_SCORE", "0.10"))


def secret_key() -> str:
    key = os.getenv("SECRET_KEY", "")
    if len(key) < 32 or key.startswith("replace-"):
        raise RuntimeError("Set SECRET_KEY: run python -m scripts.setup_env")
    return key
