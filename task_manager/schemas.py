from typing import Literal, Optional
from pydantic import BaseModel, Field, field_validator


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50, examples=["Study FastAPI"])
    priority: Literal["low", "medium", "high"]
    description: Optional[str] = Field("No description", examples=["Watch lecture 3"])

    @field_validator("title")
    def check_title(cls, value):
        if not value[0].isupper():
            raise ValueError("title must start with uppercase letter")
        return value


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=50, examples=["Study Pydantic"])
    priority: Optional[Literal["low", "medium", "high"]] = None
    description: Optional[str] = Field(None, examples=["Updated description"])

    @field_validator("title")
    def check_title(cls, value):
        # only check if title is sent
        if value is not None and not value[0].isupper():
            raise ValueError("title must start with uppercase letter")
        return value


class TaskResponse(BaseModel):
    task_id: int
    title: str
    priority: str
    description: str
    status: str


if __name__ == "__main__":
    t = TaskCreate(title="Finish homework", priority="high")
    print(t.model_dump())
    print(t.model_dump_json())
