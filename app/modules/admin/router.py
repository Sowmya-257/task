from fastapi import APIRouter, Depends
from app.core.security import require_admin
from app.db.mongodb import db

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/logs")
async def get_logs(user=Depends(require_admin)):
    logs = []
    async for log in db.audit_logs.find():
        log["_id"] = str(log["_id"])
        logs.append(log)
    return logs