from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

import crud.todo_crud as todo_crud
from crud.user_crud import get_current_user
from db import get_async_db
from models import UserModel
from schemas.todo_schemas import TodoBaseSchema, TodoUpdateSchema, TodoResponseSchema

todo_router = APIRouter()


@todo_router.get("", response_model=List[TodoResponseSchema])
async def get_my_todos_view(
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user),
):
    todos = await todo_crud.get_user_todos(db, current_user)
    return todos


@todo_router.post("", response_model=List[TodoResponseSchema])
async def add_todo_view(
    todo_data: TodoBaseSchema,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user),
):
    await todo_crud.add_todo(db, current_user, todo_data)
    todos = await todo_crud.get_user_todos(db, current_user)
    return todos


@todo_router.put("", response_model=List[TodoResponseSchema])
async def update_todo_view(
    todo_data: TodoUpdateSchema,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user),
):
    await todo_crud.update_todo(db, todo_data)
    todos = await todo_crud.get_user_todos(db, current_user)
    return todos


@todo_router.delete("/{todo_id:int}", response_model=List[TodoResponseSchema])
async def delete_todo_view(
    todo_id: int,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user),
):
    await todo_crud.delete_todo(db, todo_id)
    todos = await todo_crud.get_user_todos(db, current_user)
    return todos
