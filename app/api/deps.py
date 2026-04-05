from typing import AsyncGenerator, Annotated
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.auth.service import get_user_by_username
from app.core.database import AsyncSessionLocal
from app.core.config import settings
from app.api.auth.schemas import TokenData
from app.models import User
from app.core.exceptions import InvalidTokenException

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as db:
        yield db

SessionDep = Annotated[AsyncSession, Depends(get_db)]
TokenDep = Annotated[str, Depends(oauth2_scheme)]

async def get_current_user(token: TokenDep, db: SessionDep) -> User:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        username: str = payload.get("sub")
        if username is None:
            raise InvalidTokenException()
        token_data = TokenData(username=username)
    except JWTError:
        raise InvalidTokenException()
        
    user = await get_user_by_username(db, token_data.username)
    if user is None:
        raise InvalidTokenException()
    return user

CurrentUser = Annotated[User, Depends(get_current_user)]
