from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from models import TodoModel, UserModel
from schemas.todo_schemas import TodoSchema, TodoUpdateSchema


async def add_todo(
    db: AsyncSession,
    current_user: UserModel,
    todo_data: TodoSchema,
):
    todo = TodoModel(
        text=todo_data.text,
        completed=todo_data.completed,
        owner_id=current_user.id,
    )
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo


async def update_todo(
    db: AsyncSession,
    new_todo: TodoUpdateSchema,
):
    result = await db.execute(select(TodoModel).filter(TodoModel.id == new_todo.id))
    todo = result.scalar_one_or_none()
    if not todo:
        return None
    todo.text = new_todo.text
    todo.completed = new_todo.completed
    await db.commit()
    await db.refresh(todo)
    return todo


async def delete_todo(
    db: AsyncSession,
    todo_id: int,
):
    result = await db.execute(select(TodoModel).filter(TodoModel.id == todo_id))
    todo = result.scalar_one_or_none()
    if not todo:
        return None
    await db.delete(todo)
    await db.commit()
    return True


async def get_user_todos(
    db: AsyncSession,
    current_user: UserModel,
) -> List[TodoModel]:
    result = await db.execute(
        select(TodoModel).filter(TodoModel.owner_id == current_user.id)
    )
    todos = result.scalars().all()
    return todos
