from app.db.mongodb import db
from app.core.security import hash_password, verify_password, create_access_token
from fastapi import HTTPException

async def register_user(data):
    existing = await db.users.find_one({"email": data.email})
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    user = {
        "email": data.email,
        "password": hash_password(data.password),
        "role": data.role
    }

    await db.users.insert_one(user)
    return {"msg": "User registered successfully"}

async def login_user(data):
    user = await db.users.find_one({"email": data.email})
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "sub": user["email"],
        "role": user["role"]
    })

    return {"access_token": token}