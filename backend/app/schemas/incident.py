from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class IncidentBase(BaseModel):
    title: str
    description: str
    service: str
    impact: int = Field(ge=1, le=5)
    urgency: int = Field(ge=1, le=5)


class IncidentCreate(IncidentBase):
    assignee_id: Optional[int] = None


class IncidentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    service: Optional[str] = None
    impact: Optional[int] = Field(default=None, ge=1, le=5)
    urgency: Optional[int] = Field(default=None, ge=1, le=5)
    status: Optional[str] = None
    assignee_id: Optional[int] = None


class IncidentRead(IncidentBase):
    id: int
    priority: str
    status: str
    assignee_id: Optional[int]
    created_by: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
