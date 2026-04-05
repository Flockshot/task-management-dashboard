from datetime import timedelta
from fastapi import APIRouter, Depends
from typing import Annotated
from fastapi.security import OAuth2PasswordRequestForm
from app.api.deps import SessionDep, CurrentUser
from app.api.auth.schemas import User as UserSchema, UserCreate, Token, ForgotPasswordRequest, ResetPasswordRequest, ChangePasswordRequest
from app.core.security import create_access_token
from app.core.config import settings
from app.api.auth.service import (
    create_user,
    authenticate_user,
    generate_password_reset_otp,
    reset_password_with_otp,
    change_user_password,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/signup", response_model=UserSchema)
async def signup(user: UserCreate, db: SessionDep):
    return await create_user(db, user)

@router.post("/login", response_model=Token)
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: SessionDep):
    db_user = await authenticate_user(db, form_data.username, form_data.password)
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": db_user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/forget-password")
async def forget_password(request: ForgotPasswordRequest, db: SessionDep):
    otp_code = await generate_password_reset_otp(db, request.username)
    print(f"--- OTP for user {request.username} is: {otp_code} ---")
    return {"message": "OTP generated successfully."}

@router.post("/reset-password")
async def reset_password(request: ResetPasswordRequest, db: SessionDep):
    await reset_password_with_otp(db, request.username, request.otp, request.new_password)
    return {"message": "Password reset successfully"}

@router.post("/change-password")
async def change_password(request: ChangePasswordRequest, current_user: CurrentUser, db: SessionDep):
    await change_user_password(db, current_user, request.old_password, request.new_password)
    return {"message": "Password changed successfully"}
