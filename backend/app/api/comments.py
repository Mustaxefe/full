from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.db.session import get_db
from app.models.comment import Comment
from app.models.incident import Incident
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentRead
from app.services.audit import log_action

router = APIRouter(prefix="/incidents/{incident_id}/comments", tags=["comments"])


@router.post("/", response_model=CommentRead)
def create_comment(
    incident_id: int,
    payload: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst")),
) -> Comment:
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if not incident:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    comment = Comment(
        incident_id=incident_id,
        author_id=current_user.id,
        text=payload.text,
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    log_action(
        db,
        actor_id=current_user.id,
        action="comment",
        entity="incident",
        entity_id=incident_id,
        before_json=None,
        after_json={"comment_id": comment.id},
    )
    return comment


@router.get("/", response_model=list[CommentRead])
def list_comments(
    incident_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_role("admin", "analyst", "reader")),
) -> list[Comment]:
    return (
        db.query(Comment)
        .filter(Comment.incident_id == incident_id)
        .order_by(Comment.created_at.asc())
        .all()
    )
