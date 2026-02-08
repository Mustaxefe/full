from datetime import datetime

from pydantic import BaseModel


class CommentCreate(BaseModel):
    text: str


class CommentRead(BaseModel):
    id: int
    incident_id: int
    author_id: int
    text: str
    created_at: datetime

    class Config:
        from_attributes = True
