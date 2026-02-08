from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class AuditLogRead(BaseModel):
    id: int
    actor_id: int
    action: str
    entity: str
    entity_id: int
    before_json: Optional[Any]
    after_json: Optional[Any]
    created_at: datetime

    class Config:
        from_attributes = True
