from pydantic import BaseModel, Field
from typing import Optional

class TodoBase(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = ""
    status: Optional[str] = "pending"

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class TodoOut(BaseModel):
    id: str | int
    title: str
    description: str
    status: str
    created_at: Optional[str] = None
