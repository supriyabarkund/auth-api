from fastapi import APIRouter, HTTPException
from schemas.auth import (
    RegisterRequest,
    LoginRequest
)
from fake_db import users
from utils.hashing import (
    hash_password,
    verify_password
)
from utils.jwt_handler import create_access_token

router = APIRouter()

@router.post("/register")
def register(data: RegisterRequest):

    if data.username in users:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    users[data.username] = {
        "username": data.username,
        "password": hash_password(data.password)
    }

    return {"message": "User registered"}

@router.post("/login")
def login(data: LoginRequest):

    user = users.get(data.username)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        data.password,
        user["password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {"sub": data.username}
    )

    return {"access_token": token}