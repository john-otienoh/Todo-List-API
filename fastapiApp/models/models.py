from datetime import datetime
from typing import List, Optional
from sqlalchemy import String, DateTime, func, Integer, Boolean, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from database.database import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True
    )
    email: Mapped[str] = mapped_column(
        String(255), 
        unique=True, 
        index=True, 
        nullable=False
    )
    password_hash: Mapped[str] = mapped_column(
        String(255), 
        nullable=False
    )
    user_name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    # updated_at: Mapped[datetime] = mapped_column(onupdate=func.now())
    

    # Relationships
    # todos: Mapped[List["Todo"]] = relationship(
    #     "Todo", 
    #     back_populates="owner", 
    #     cascade="all, delete-orphan"
    

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, email={self.email!r})"
    
class Task(Base):
    __tablename__ = "todos"

    # Columns
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    # Foreign key
    # user_id: Mapped[int] = mapped_column(
    #     Integer, 
    #     ForeignKey("users.id", ondelete="CASCADE"), 
    #     nullable=False
    # )
    
    # # Relationships
    # owner: Mapped["User"] = relationship(
    #     "User", 
    #     back_populates="todos"
    # )
    
    def __repr__(self) -> str:
        return f"Todo(id={self.id!r}, title={self.title!r}, completed={self.completed!r})"
    