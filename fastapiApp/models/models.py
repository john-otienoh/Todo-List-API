from sqlalchemy import Integer, String, Text, DateTime, Enum, ForeignKey
from datetime import datetime, timezone
from typing import Optional, List
from sqlalchemy.orm import Mapped, mapped_column, relationship, DeclarativeBase
from enum import Enum as PyEnum


class Base(DeclarativeBase):
    pass

class Role(PyEnum):
    USER = "user"
    ADMIN = "admin"
    STAFF = "staff"

class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="todo")
    priority: Mapped[int] = mapped_column(Integer, default=1)
    due_date: Mapped[Optional[datetime]] = mapped_column(DateTime)
    user: Mapped["User"] = relationship(back_populates="todos")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self) -> str:
        return f"<Todo id={self.id}, title='{self.title}', status='{self.status}'>"
    

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )
    role: Mapped[Role] = mapped_column(
        Enum(Role, name="role_enum", native_enum=False),
        default=Role.USER,
        nullable=False
    )
    # todos: Mapped[List["Todo"]] = relationship(
    #     back_populates="user",
    #     cascade="all, delete-orphan",
    # )

    def __repr__(self) -> str:
        return f"<User id={self.id}, username='{self.username}'>"
