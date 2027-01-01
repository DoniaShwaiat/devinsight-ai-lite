from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

Role = Literal["reporter", "reviewer", "developer"]
Priority = Literal["low", "medium", "high"]
Status = Literal["new", "under_review", "accepted",
                 "rejected", "in_progress", "resolved"]
Category = Literal["bug", "feature", "documentation", "performance"]
EMAIL = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class Input(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")


class Register(Input):
    # No role field: nobody can register as a reviewer.
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(max_length=200, pattern=EMAIL)
    password: str = Field(min_length=10, max_length=128)


class Login(Input):
    email: str = Field(max_length=200)
    password: str = Field(max_length=128)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    role: Role


class IssueCreate(Input):
    # No reporter_id: the reporter comes from the login.
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=2000)
    priority: Priority = "medium"
    category: Category


class IssueUpdate(Input):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, min_length=1, max_length=2000)
    priority: Priority | None = None
    category: Category | None = None
    status: Status | None = None
    assignee_id: int | None = None

    @field_validator("title", "description", "priority", "category", "status")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("cannot be null")
        return value


class IssueOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    reporter_id: int
    assignee_id: int | None
    title: str
    description: str
    priority: Priority
    status: Status
    category: Category
    predicted_category: Category | None
    prediction_confidence: float | None
    duplicate_of_id: int | None


class Draft(Input):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=2000)


class Duplicate(Input):
    duplicate_of_id: int
