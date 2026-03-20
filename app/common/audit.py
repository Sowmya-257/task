from app.db.mongodb import db
from datetime import datetime

async def log_action(user_email, action, entity, entity_id=None, details=None):
    log = {
        "user": user_email,
        "action": action,
        "entity": entity,
        "entity_id": entity_id,
        "details": details,
        "timestamp": datetime.utcnow()
    }
    await db.audit_logs.insert_one(log)