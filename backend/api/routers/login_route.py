from fastapi import APIRouter, HTTPException, Depends
from api.controller.login_controller import *
from api.middlewares.jwt_middleware import *
from api.schemas.login import *
from api.middlewares.jwt_middleware import get_current_user
router = APIRouter(tags=["Login"])

@router.post("/login", description="Endpoint for login")
async def login(body: LoginRequest, current_user: dict = Depends(get_current_user)):
    print("current_user:::", current_user)
    return await login_user(body)
