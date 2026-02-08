from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_role
from app.db.session import get_db
from app.models.incident import Incident
from app.models.user import User
from app.schemas.incident import IncidentCreate, IncidentRead, IncidentUpdate
from app.services.audit import log_action
from app.utils.priority import calculate_priority

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.post("/", response_model=IncidentRead)
def create_incident(
    payload: IncidentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst")),
) -> Incident:
    _, priority_label = calculate_priority(payload.impact, payload.urgency)
    incident = Incident(
        title=payload.title,
        description=payload.description,
        service=payload.service,
        impact=payload.impact,
        urgency=payload.urgency,
        priority=priority_label,
        status="open",
        assignee_id=payload.assignee_id,
        created_by=current_user.id,
    )
    db.add(incident)
    db.commit()
    db.refresh(incident)
    log_action(
        db,
        actor_id=current_user.id,
        action="create",
        entity="incident",
        entity_id=incident.id,
        before_json=None,
        after_json={
            "title": incident.title,
            "status": incident.status,
            "assignee_id": incident.assignee_id,
        },
    )
    return incident


@router.get("/", response_model=list[IncidentRead])
def list_incidents(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> list[Incident]:
    return db.query(Incident).order_by(Incident.created_at.desc()).all()


@router.get("/{incident_id}", response_model=IncidentRead)
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> Incident:
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if not incident:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    return incident


@router.patch("/{incident_id}", response_model=IncidentRead)
def update_incident(
    incident_id: int,
    payload: IncidentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst")),
) -> Incident:
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if not incident:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")

    before = {
        "title": incident.title,
        "description": incident.description,
        "service": incident.service,
        "impact": incident.impact,
        "urgency": incident.urgency,
        "priority": incident.priority,
        "status": incident.status,
        "assignee_id": incident.assignee_id,
    }

    if payload.status:
        if payload.status == "resolved" and not incident.assignee_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot resolve without assignee",
            )
        if payload.status == "closed" and incident.status != "resolved":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot close unless resolved",
            )
        incident.status = payload.status

    if payload.title is not None:
        incident.title = payload.title
    if payload.description is not None:
        incident.description = payload.description
    if payload.service is not None:
        incident.service = payload.service
    if payload.impact is not None:
        incident.impact = payload.impact
    if payload.urgency is not None:
        incident.urgency = payload.urgency
    if payload.assignee_id is not None:
        incident.assignee_id = payload.assignee_id

    if payload.impact is not None or payload.urgency is not None:
        _, priority_label = calculate_priority(incident.impact, incident.urgency)
        incident.priority = priority_label

    db.commit()
    db.refresh(incident)

    after = {
        "title": incident.title,
        "description": incident.description,
        "service": incident.service,
        "impact": incident.impact,
        "urgency": incident.urgency,
        "priority": incident.priority,
        "status": incident.status,
        "assignee_id": incident.assignee_id,
    }
    log_action(
        db,
        actor_id=current_user.id,
        action="update",
        entity="incident",
        entity_id=incident.id,
        before_json=before,
        after_json=after,
    )
    return incident
