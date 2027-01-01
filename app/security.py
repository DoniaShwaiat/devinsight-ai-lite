from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app import config, models
from app.database import get_db

hasher = PasswordHasher()  # Argon2id
DUMMY_HASH = hasher.hash("not-a-real-password")


def hash_password(password: str) -> str:
    return hasher.hash(password)


def password_matches(password: str, password_hash: str) -> bool:
    try:
        return hasher.verify(password_hash, password)
    except VerificationError:
        return False


def create_token(user_id: int) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=config.TOKEN_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": expires},
                      config.secret_key(), algorithm="HS256")


def current_user(request: Request, db: Session = Depends(get_db)) -> models.User:
    """401 unless a valid token arrives in the header or the cookie."""
    header = request.headers.get("Authorization", "")
    token = header[7:] if header.startswith("Bearer ") else request.cookies.get("token")
    if token:
        try:
            data = jwt.decode(token, config.secret_key(), algorithms=["HS256"],
                              options={"require": ["exp", "sub"]})
            user = db.get(models.User, int(data["sub"]))
            if user:
                return user
        except (jwt.InvalidTokenError, ValueError):
            pass
    raise HTTPException(401, "Please log in.")


def require_can_change(user: models.User, issue: models.Issue):
    """The one access rule: reporter, assignee or reviewer."""
    if user.role != "reviewer" and user.id not in (issue.reporter_id,
                                                   issue.assignee_id):
        raise HTTPException(
            403, "Only the reporter, the assignee or a reviewer can change this issue.")


def require_reviewer(user: models.User):
    if user.role != "reviewer":
        raise HTTPException(403, "Only a reviewer can do this.")
