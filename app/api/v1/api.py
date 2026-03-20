from fastapi import APIRouter
from app.db.mongodb import db
from app.modules.auth.router import router as auth_router
from app.modules.tasks.router import router as task_router
from app.modules.admin.router import router as admin_router
api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(task_router)
api_router.include_router(admin_router)

@api_router.get("/")
def root():
    return {"message": "API V1 running successfully!"}

@api_router.get("/test-db")
async def test_db():
    await db.test.insert_one({"msg": "hello"})
    return {"status": "MongoDB connected "}