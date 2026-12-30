from fastapi.staticfiles import StaticFiles
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import Base, engine, get_db

Base.metadata.create_all(engine)
app = FastAPI(title="DevInsight AI Lite")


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


@app.post("/users", response_model=schemas.UserOut, status_code=201)
def create_user(data: schemas.UserCreate, db: Session = Depends(get_db)):
    user = models.User(**data.model_dump())
    db.add(user)
    commit(db)
    return user


@app.post("/issues", response_model=schemas.IssueOut, status_code=201)
def create_issue(data: schemas.IssueCreate, db: Session = Depends(get_db)):
    find(db, models.User, data.reporter_id)
    issue = models.Issue(**data.model_dump())
    db.add(issue)
    commit(db)
    return issue


@app.get("/issues", response_model=list[schemas.IssueOut])
def list_issues(status: schemas.Status | None = None,
                priority: schemas.Priority | None = None,
                db: Session = Depends(get_db)):
    query = db.query(models.Issue)
    if status:
        query = query.filter(models.Issue.status == status)
    if priority:
        query = query.filter(models.Issue.priority == priority)
    return query.all()


@app.get("/issues/{issue_id}", response_model=schemas.IssueOut)
def get_issue(issue_id: int, db: Session = Depends(get_db)):
    return find(db, models.Issue, issue_id)


@app.patch("/issues/{issue_id}", response_model=schemas.IssueOut)
def update_issue(issue_id: int, data: schemas.IssueUpdate,
                 db: Session = Depends(get_db)):
    issue = find(db, models.Issue, issue_id)
    changes = data.model_dump(exclude_unset=True)
    if changes.get("assignee_id") is not None:
        find(db, models.User, changes["assignee_id"])
    for key, value in changes.items():
        setattr(issue, key, value)
    commit(db)
    return issue


@app.delete("/issues/{issue_id}", status_code=204)
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    db.delete(find(db, models.Issue, issue_id))
    commit(db)
@app.get("/users", response_model=list[schemas.UserOut])
def list_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()


app.mount("/", StaticFiles(directory="app/static", html=True), name="static")    