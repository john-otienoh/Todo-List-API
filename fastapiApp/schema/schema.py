from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import List, Optional
from enum import Enum

from dataclasses import dataclass
from datetime import datetime

class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"
    MANAGER= "manager"


class TodoBase(BaseModel):
    title: str = Field(..., example="Buy groceries")
    description: Optional[str] = Field(None, example="Milk, bread, eggs")
    status: Optional[str] = Field("pending", example="completed")
    priority: Optional[int] = Field(1, ge=1, le=5, example=3)
    due_date: Optional[datetime] = Field(None, example="2025-10-15T10:00:00Z")


class TodoCreate(TodoBase):
    pass


class TodoResponse(TodoBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True

@dataclass
class SignUser:
    username: str
    email: EmailStr
    role: Role

class NewUser(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(..., min_length=8)
    role: Role

    class Config:
        orm_mode =True

class ResUser(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime
    updated_at: datetime
    role: Role
    # todos: Optional[List[TodoResponse]]

    class Config:
	    orm_mode = True

class ResUpdateUser(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime
    updated_at: datetime
    password: str = Field(..., min_length=8)
    role: Role
    # todos: Optional[List[TodoResponse]]

    class Config:
	    orm_mode = True
            
class Login(BaseModel):
	email: str
	password: EmailStr

	class Config:
	    orm_mode = True
		
class DeletionSuccess(BaseModel):
    status: str = "Success"
    message: str = "User deleted successfully."
