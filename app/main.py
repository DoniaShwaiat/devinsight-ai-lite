import logging
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app import ai, config, models, schemas, security
from app.database import Base, engine, get_db
from app.security import current_user

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(app: FastAPI):
    config.secret_key()  # fail at startup, not on the first login
    Base.metadata.create_all(engine)
    app.state.model = ai.load_model()  # loaded once
    yield


app = FastAPI(title="DevInsight AI Lite", lifespan=lifespan)


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "same-origin"
    return response


@app.exception_handler(RequestValidationError)
async def safe_validation_error(request: Request, error: RequestValidationError):
    # Never echo the input back: it may contain a password.
    detail = [{"loc": list(e["loc"]), "msg": e["msg"]} for e in error.errors()]
    return JSONResponse({"detail": detail}, status_code=422)


def find(db: Session, model, item_id: int):
    item = db.get(model, item_id)
    if item is None:
        raise HTTPException(404, f"{model.__name__} not found")
    return item


def commit(db: Session):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Data conflicts with existing records")


def related_issues(db: Session, title: str, description: str, skip_id=None):
    issues = [i for i in db.query(models.Issue).all() if i.id != skip_id]
    scores = ai.similarity_scores(
        ai.combine(title, description),
        [ai.combine(i.title, i.description) for i in issues])
    found = [{"id": i.id, "title": i.title, "score": s}
             for i, s in zip(issues, scores) if s >= config.DUPLICATE_MIN_SCORE]
    return sorted(found, key=lambda item: item["score"], reverse=True)[:3]


# ---------- health ----------

@app.get("/health")
def health(request: Request, db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        logger.exception("Health check: database unreachable")
        raise HTTPException(503, "Database unavailable")
    return {"status": "ok", "database": "ok",
            "model_loaded": request.app.state.model is not None}


# ---------- accounts ----------

@app.post("/auth/register", response_model=schemas.UserOut, status_code=201)
def register(data: schemas.Register, db: Session = Depends(get_db)):
    user = models.User(name=data.name, email=data.email.lower(), role="reporter",
                       password_hash=security.hash_password(data.password))
    db.add(user)
    commit(db)
    return user


@app.post("/auth/login")
def login(data: schemas.Login, response: Response, request: Request,
          db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(email=data.email.lower()).first()
    stored = user.password_hash if user else security.DUMMY_HASH
    if not security.password_matches(data.password, stored) or not user:
        raise HTTPException(401, "Wrong e-mail or password.")
    token = security.create_token(user.id)
    response.set_cookie("token", token, httponly=True, samesite="lax",
                        secure=request.url.scheme == "https",
                        max_age=config.TOKEN_MINUTES * 60)
    return {"access_token": token, "token_type": "bearer"}


@app.post("/auth/logout", status_code=204)
def logout(response: Response):
    response.delete_cookie("token")


@app.get("/auth/me", response_model=schemas.UserOut)
def me(user: models.User = Depends(current_user)):
    return user


@app.get("/users", response_model=list[schemas.UserOut])
def list_users(db: Session = Depends(get_db), user=Depends(current_user)):
    return db.query(models.User).all()


# ---------- issues ----------

@app.post("/issues", response_model=schemas.IssueOut, status_code=201)
def create_issue(data: schemas.IssueCreate, request: Request,
                 db: Session = Depends(get_db), user=Depends(current_user)):
    label, confidence = ai.predict(request.app.state.model,
                                   data.title, data.description)
    issue = models.Issue(**data.model_dump(), reporter_id=user.id,
                         predicted_category=label,
                         prediction_confidence=confidence)
    db.add(issue)
    commit(db)
    logger.info("Issue %s created", issue.id)
    return issue


@app.get("/issues", response_model=list[schemas.IssueOut])
def list_issues(status: schemas.Status | None = None,
                priority: schemas.Priority | None = None,
                db: Session = Depends(get_db), user=Depends(current_user)):
    query = db.query(models.Issue)
    if status:
        query = query.filter(models.Issue.status == status)
    if priority:
        query = query.filter(models.Issue.priority == priority)
    return query.order_by(models.Issue.id).all()


@app.get("/issues/{issue_id}", response_model=schemas.IssueOut)
def get_issue(issue_id: int, db: Session = Depends(get_db),
              user=Depends(current_user)):
    return find(db, models.Issue, issue_id)


@app.patch("/issues/{issue_id}", response_model=schemas.IssueOut)
def update_issue(issue_id: int, data: schemas.IssueUpdate,
                 db: Session = Depends(get_db), user=Depends(current_user)):
    issue = find(db, models.Issue, issue_id)
    security.require_can_change(user, issue)
    changes = data.model_dump(exclude_unset=True)
    if changes.get("assignee_id") is not None:
        find(db, models.User, changes["assignee_id"])
    for key, value in changes.items():
        setattr(issue, key, value)
    commit(db)
    return issue


@app.delete("/issues/{issue_id}", status_code=204)
def delete_issue(issue_id: int, db: Session = Depends(get_db),
                 user=Depends(current_user)):
    security.require_reviewer(user)
    db.delete(find(db, models.Issue, issue_id))
    commit(db)


# ---------- AI: it suggests, a person decides ----------

@app.post("/insights/analyze")
def analyze(data: schemas.Draft, request: Request,
            db: Session = Depends(get_db), user=Depends(current_user)):
    label, confidence = ai.predict(request.app.state.model,
                                   data.title, data.description)
    return {"category": label, "confidence": confidence,
            "related": related_issues(db, data.title, data.description)}


@app.get("/issues/{issue_id}/similar")
def similar(issue_id: int, db: Session = Depends(get_db),
            user=Depends(current_user)):
    issue = find(db, models.Issue, issue_id)
    return related_issues(db, issue.title, issue.description, skip_id=issue.id)


@app.post("/issues/{issue_id}/duplicate", response_model=schemas.IssueOut)
def mark_duplicate(issue_id: int, data: schemas.Duplicate,
                   db: Session = Depends(get_db), user=Depends(current_user)):
    security.require_reviewer(user)
    issue = find(db, models.Issue, issue_id)
    original = find(db, models.Issue, data.duplicate_of_id)
    if original.id == issue.id or original.duplicate_of_id is not None:
        raise HTTPException(422, "Choose a different issue that is not a duplicate.")
    issue.duplicate_of_id = original.id
    issue.status = "rejected"
    commit(db)
    return issue


app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
