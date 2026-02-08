from typing import Any, Optional

from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


def log_action(
    db: Session,
    actor_id: int,
    action: str,
    entity: str,
    entity_id: int,
    before_json: Optional[Any],
    after_json: Optional[Any],
) -> None:
    entry = AuditLog(
        actor_id=actor_id,
        action=action,
        entity=entity,
        entity_id=entity_id,
        before_json=before_json,
        after_json=after_json,
    )
    db.add(entry)
    db.commit()
