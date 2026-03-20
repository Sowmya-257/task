from fastapi import APIRouter, Depends, HTTPException
from app.core.security import get_current_user, require_admin
from app.modules.tasks.schemas import TaskCreate, TaskUpdate
from app.modules.tasks.service import (
    create_task_service,
    get_tasks_service,
    get_task_service,
    update_task_service,
    delete_task_service
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# =========================
# 👤 BASIC TEST ROUTES (KEEP)
# =========================

@router.get("/me")
def get_my_tasks_test(user=Depends(get_current_user)):
    return {
        "msg": "User tasks accessed",
        "user": user
    }

@router.get("/admin")
def admin_only_test(user=Depends(require_admin)):
    return {
        "msg": "Admin access granted",
        "user": user
    }

# =========================
# 🚀 REAL CRUD STARTS HERE
# =========================

# CREATE TASK
@router.post("/")
async def create_task(data: TaskCreate, user=Depends(get_current_user)):
    return await create_task_service(data, user)

# GET ALL TASKS (USER)
@router.get("/")
async def get_tasks(user=Depends(get_current_user)):
    return await get_tasks_service(user)

# GET SINGLE TASK
@router.get("/{task_id}")
async def get_task(task_id: str, user=Depends(get_current_user)):
    task = await get_task_service(task_id, user)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# UPDATE TASK
@router.put("/{task_id}")
async def update_task(task_id: str, data: TaskUpdate, user=Depends(get_current_user)):
    return await update_task_service(task_id, data, user)

# DELETE TASK
@router.delete("/{task_id}")
async def delete_task(task_id: str, user=Depends(get_current_user)):
    return await delete_task_service(task_id, user)

# 👑 ADMIN: VIEW ALL TASKS
@router.get("/admin/all")
async def get_all_tasks_admin(user=Depends(require_admin)):
    from app.db.mongodb import db
    tasks = []
    async for task in db.tasks.find():
        task["_id"] = str(task["_id"])
        tasks.append(task)
    return tasks