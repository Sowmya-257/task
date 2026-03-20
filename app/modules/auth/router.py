from fastapi import APIRouter, HTTPException
from app.modules.auth.schemas import UserRegister, UserLogin
from app.modules.auth.service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def register(data: UserRegister):
    try:
        return await register_user(data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
async def login(data: UserLogin):
    try:
        return await login_user(data)
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))