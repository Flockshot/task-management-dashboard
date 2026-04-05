from sqlalchemy import select, desc, delete
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta, timezone

from app.utils import generate_otp
from app.core.config import settings

from app.models import User, PasswordResetOTP
from app.api.auth.schemas import UserCreate
from app.core.security import get_password_hash, verify_password
from app.core.exceptions import (
    UserNotFoundException, UsernameAlreadyExistsException, InvalidCredentialsException,
    InvalidOTPException, ExpiredOTPException, IncorrectPasswordException
)


async def get_user_by_username(db: AsyncSession, username: str) -> User | None:
    result = await db.execute(select(User).filter(User.username == username))
    return result.scalars().first()

async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    result = await db.execute(select(User).filter(User.email == email))
    return result.scalars().first()

async def get_otp(db: AsyncSession, user_id: int, otp_code: str) -> PasswordResetOTP | None:
    result = await db.execute(
        select(PasswordResetOTP).filter(
            PasswordResetOTP.user_id == user_id,
            PasswordResetOTP.otp == otp_code.strip()
        ).order_by(desc(PasswordResetOTP.id))
    )
    return result.scalars().first()


async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    db_user = await get_user_by_username(db, user_in.username) or await get_user_by_email(db, user_in.email)
    if db_user:
        raise UsernameAlreadyExistsException()

    hashed_password = get_password_hash(user_in.password)
    db_user = User(username=user_in.username, email=user_in.email, hashed_password=hashed_password)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


async def authenticate_user(db: AsyncSession, username: str, password: str) -> User:
    db_user = await get_user_by_username(db, username)
    if not db_user or not verify_password(password, db_user.hashed_password):
        raise InvalidCredentialsException()
    return db_user


async def generate_password_reset_otp(db: AsyncSession, username: str) -> str:
    db_user = await get_user_by_username(db, username)
    if not db_user:
        raise UserNotFoundException()

    # Delete old OTPs
    await db.execute(delete(PasswordResetOTP).filter(PasswordResetOTP.user_id == db_user.id))

    otp_code = generate_otp(digits=settings.otp_digits)
    expiry = datetime.now(timezone.utc) + timedelta(minutes=settings.otp_expire_minutes)

    otp_record = PasswordResetOTP(user_id=db_user.id, otp=otp_code, expiry=expiry)
    db.add(otp_record)
    await db.commit()
    return otp_code


async def reset_password_with_otp(db: AsyncSession, username: str, otp: str, new_password: str):
    db_user = await get_user_by_username(db, username)
    if not db_user:
        raise UserNotFoundException()

    otp_record = await get_otp(db, db_user.id, otp)

    if not otp_record:
        raise InvalidOTPException()
    if otp_record.expiry < datetime.now(timezone.utc):
        raise ExpiredOTPException()

    db_user.hashed_password = get_password_hash(new_password)
    await db.delete(otp_record)
    await db.commit()


async def change_user_password(db: AsyncSession, user: User, old_password: str, new_password: str):
    if not verify_password(old_password, user.hashed_password):
        raise IncorrectPasswordException()

    user.hashed_password = get_password_hash(new_password)
    await db.commit()
