from fastapi import APIRouter, HTTPException, Depends
from api.controller.login_controller import *
from api.middlewares.jwt_middleware import *
from api.schemas.login import *
from api.middlewares.jwt_middleware import get_current_user
router = APIRouter(tags=["Login"])

@router.post("/admin_signup", description="Endpoint for admin signup")
async def admin_signup(body: AdminSignupRequest):
    return await admin_create_account(body)

@router.post("/login", description="Endpoint for login")
async def login(body: LoginRequest):
    return await login_user(body)

@router.post("/invite_user", description="Endpoint to invite a user")
async def invite_user(body: InviteUserRequest, current_user: dict = Depends(get_current_user)):
    return await send_invite_user(body, current_user)

@router.get("/verify_invited_user", description="Endpoint to invite a user")
async def verify_invite(token:str):
    return await verify_user_invitation(token)

@router.post("/set_password", description="Endpoint to invite a user")
async def set_user_password(body: SetPassword, current_user: dict = Depends(get_current_user)):
    return await set_new_password(body, current_user)

@router.post("/forget_password", description="Endpoint for forget password")
async def update_password(body: ForgetPasswordRequest):
    return await forget_password(body)