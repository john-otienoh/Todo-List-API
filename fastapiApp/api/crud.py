from sqlalchemy.ext.ayncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime
from typing import Optional
from .database import Todo

async def create_todo(
        db_session: AsyncSession,
        user_id: int, 
        title: str,
        status: str = "todo",
        priority: int,
        due_date:Optional[datetime] = None,
        description: Optional[str] = None
) -> int:
    todo = Todo(
        user_id=user_id,
        title=title,
        status=status,
        priority=priority,
        description=description,
        due_date=due_date,
    )
    async with db_session.begin():
        db_session.add(todo)
        await db_session.flush()
    return todo.id

async def get_todo(
        db_session: AsyncSession,
        todo_id: int
) -> Todo | None:
    query = (
        select(Todo).where(Todo.id==todo_id).limit(1)
    )
    async with db_session as session:
        todos = await session.execute(query)
        return todos.scalar_one_or_none()

