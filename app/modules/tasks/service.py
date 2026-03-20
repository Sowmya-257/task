from app.modules.tasks import repository
from app.common.audit import log_action

async def create_task_service(data, user):
    task = await repository.create_task(data, user["email"])
    await log_action(user["email"], "CREATE", "TASK", task["_id"])
    return task

async def get_tasks_service(user):
    return await repository.get_tasks(user["email"])

async def get_task_service(task_id, user):
    return await repository.get_task(task_id, user["email"])

async def update_task_service(task_id, data, user):
    task = await repository.update_task(task_id, data, user["email"])
    await log_action(user["email"], "UPDATE", "TASK", task_id)
    return task

async def delete_task_service(task_id, user):
    await repository.delete_task(task_id, user["email"])
    await log_action(user["email"], "DELETE", "TASK", task_id)
    return {"msg": "Task deleted"}