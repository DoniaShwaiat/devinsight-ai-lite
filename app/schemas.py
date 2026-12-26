from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

Role = Literal["reporter", "reviewer", "developer"]
Priority = Literal["low", "medium", "high"]
Status = Literal["new", "under_review", "accepted",
                 "rejected", "in_progress", "resolved"]


class Input(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")


class UserCreate(Input):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(max_length=200, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    role: Role


class UserOut(UserCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int


class IssueCreate(Input):
    reporter_id: int
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=2000)
    priority: Priority = "medium"


class IssueUpdate(Input):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, min_length=1, max_length=2000)
    priority: Priority | None = None
    status: Status | None = None
    assignee_id: int | None = None

    @field_validator("title", "description", "priority", "status")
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