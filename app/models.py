from sqlalchemy import CheckConstraint, Column, Float, ForeignKey, Integer, String
from app.database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(200), nullable=False, unique=True)
    role = Column(String(20), nullable=False)
    password_hash = Column(String(200), nullable=False)
    __table_args__ = (
        CheckConstraint("role IN ('reporter','reviewer','developer')"),
    )


class Issue(Base):
    __tablename__ = "issues"
    id = Column(Integer, primary_key=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assignee_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String(200), nullable=False)
    description = Column(String(2000), nullable=False)
    priority = Column(String(10), nullable=False, default="medium")
    status = Column(String(20), nullable=False, default="new")
    category = Column(String(20), nullable=False)  # chosen by a person
    predicted_category = Column(String(20))  # suggested by the model
    prediction_confidence = Column(Float)
    duplicate_of_id = Column(Integer, ForeignKey("issues.id", ondelete="SET NULL"))
    __table_args__ = (
        CheckConstraint("priority IN ('low','medium','high')"),
        CheckConstraint(
            "status IN ('new','under_review','accepted',"
            "'rejected','in_progress','resolved')"
        ),
        CheckConstraint(
            "category IN ('bug','feature','documentation','performance')"
        ),
    )
