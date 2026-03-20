from app.db.mongodb import db
from datetime import datetime
from bson import ObjectId

def serialize_task(task):
    task["_id"] = str(task["_id"])
    return task

async def create_task(data, user_email):
    task = {
        "title": data.title,
        "description": data.description,
        "status": "pending",
        "created_by": user_email,
        "created_at": datetime.utcnow()
    }
    result = await db.tasks.insert_one(task)
    task["_id"] = result.inserted_id
    return serialize_task(task)

async def get_tasks(user_email):
    tasks = []
    async for task in db.tasks.find({"created_by": user_email}):
        tasks.append(serialize_task(task))
    return tasks

async def get_task(task_id, user_email):
    task = await db.tasks.find_one({"_id": ObjectId(task_id), "created_by": user_email})
    return serialize_task(task) if task else None

async def update_task(task_id, data, user_email):
    update_data = {k: v for k, v in data.dict().items() if v is not None}
    await db.tasks.update_one(
        {"_id": ObjectId(task_id), "created_by": user_email},
        {"$set": update_data}
    )
    return await get_task(task_id, user_email)

async def delete_task(task_id, user_email):
    await db.tasks.delete_one({"_id": ObjectId(task_id), "created_by": user_email})
    return {"msg": "Task deleted"}