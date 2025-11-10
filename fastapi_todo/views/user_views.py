from datetime import timedelta
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_401_UNAUTHORIZED

from crud import user_crud
from crud.user_crud import get_current_user
from db import get_async_db
from models import UserModel
from schemas.token_schemas import TokenSchema
from schemas.user_schemas import UserSchema, UserCreateSchema
from utils.security import authenticate_user, create_access_token

ACCESS_TOKEN_EXPIRE_MINUTES = 30

user_router = APIRouter()


@user_router.get("", response_model=List[UserSchema])
async def users(db: AsyncSession = Depends(get_async_db)):
    users = await user_crud.get_all_users(db)
    return users


@user_router.get("/{email:str}", response_model=UserSchema)
async def get_user(email: str, db: AsyncSession = Depends(get_async_db)):
    user = await user_crud.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@user_router.post("", response_model=UserSchema)
async def sign_up(user_data: UserCreateSchema, db: AsyncSession = Depends(get_async_db)):
    existing_user = await user_crud.get_user_by_email(db, user_data.email)
    if existing_user:
        raise HTTPException(status_code=409, detail="Email already exists")

    new_user = await user_crud.add_user(db, user_data)
    return new_user


@user_router.post("/login", response_model=TokenSchema)
async def login_for_access_token(
    db: AsyncSession = Depends(get_async_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
):
    user_data = await authenticate_user(db, form_data.username, form_data.password)
    if not user_data:
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": user_data.email}, expires_delta=token_expires)
    return {"access_token": access_token, "token_type": "bearer"}


@user_router.get("/me", response_model=UserSchema)
async def get_me(current_user: UserModel = Depends(get_current_user)):
    return current_user
