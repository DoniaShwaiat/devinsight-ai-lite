import pytest
from fastapi.testclient import TestClient

from app import models
from app.database import Base, SessionLocal, engine, normalize_url
from app.main import app

PASSWORD = "a-long-test-password"
ISSUE = {"title": "Login crashes", "description": "The app crashes on login",
         "category": "bug"}


@pytest.fixture
def client():
    Base.metadata.drop_all(engine)
    with TestClient(app) as c:
        yield c


def login(client, name):
    email = f"{name}@example.com"
    client.post("/auth/register",
                json={"name": name, "email": email, "password": PASSWORD})
    token = client.post("/auth/login",
                        json={"email": email, "password": PASSWORD}).json()["access_token"]
    client.cookies.clear()
    return {"Authorization": f"Bearer {token}"}


def test_login_is_required(client):
    assert client.get("/issues").status_code == 401


def test_password_is_hashed_and_role_cannot_be_chosen(client):
    body = {"name": "n", "email": "n@example.com", "password": PASSWORD,
            "role": "reviewer"}
    response = client.post("/auth/register", json=body)
    assert response.status_code == 422
    assert PASSWORD not in response.text
    login(client, "a")
    with SessionLocal() as db:
        assert db.query(models.User).first().password_hash.startswith("$argon2id$")


def test_prediction_is_stored_and_reporter_comes_from_login(client):
    me = login(client, "a")
    issue = client.post("/issues", json=ISSUE, headers=me).json()
    assert issue["predicted_category"] and issue["reporter_id"] == 1
    assert client.post("/issues", json={**ISSUE, "reporter_id": 9},
                       headers=me).status_code == 422


def test_other_user_is_refused(client):
    a, b = login(client, "a"), login(client, "b")
    client.post("/issues", json=ISSUE, headers=a)
    assert client.patch("/issues/1", json={"status": "resolved"},
                        headers=b).status_code == 403
    assert client.delete("/issues/1", headers=a).status_code == 403
    assert client.patch("/issues/1", json={"status": "resolved"},
                        headers=a).status_code == 200


def test_reviewer_decides_duplicates(client):
    a = login(client, "a")
    client.post("/issues", json=ISSUE, headers=a)
    client.post("/issues", json=ISSUE, headers=a)
    assert client.get("/issues/2/similar", headers=a).json()[0]["id"] == 1
    body = {"duplicate_of_id": 1}
    assert client.post("/issues/2/duplicate", json=body, headers=a).status_code == 403
    with SessionLocal() as db:
        db.get(models.User, 1).role = "reviewer"
        db.commit()
    done = client.post("/issues/2/duplicate", json=body, headers=a).json()
    assert done["duplicate_of_id"] == 1


def test_cookie_flags_and_wrong_password(client):
    login(client, "a")
    bad = client.post("/auth/login",
                      json={"email": "a@example.com", "password": "wrong"})
    assert bad.status_code == 401
    good = client.post("/auth/login",
                       json={"email": "a@example.com", "password": PASSWORD})
    cookie = good.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=lax" in cookie


def test_health_is_public(client):
    assert client.get("/health").json() == {
        "status": "ok", "database": "ok", "model_loaded": True}


def test_invalid_issue_is_rejected(client):
    me = login(client, "a")
    for change in ({"title": "   "}, {"category": "other"}, {"priority": "urgent"}):
        response = client.post("/issues", json={**ISSUE, **change}, headers=me)
        assert response.status_code == 422
    assert client.get("/issues", headers=me).json() == []


def test_neon_url_uses_psycopg():
    assert normalize_url("postgresql://u:p@host/db") == "postgresql+psycopg://u:p@host/db"
    assert normalize_url("sqlite:///x.db") == "sqlite:///x.db"
