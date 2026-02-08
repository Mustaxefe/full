from fastapi import FastAPI

from app.api import audit_logs, auth, comments, incidents, users
from app.core.config import settings

app = FastAPI(title=settings.app_name)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(incidents.router)
app.include_router(comments.router)
app.include_router(audit_logs.router)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
