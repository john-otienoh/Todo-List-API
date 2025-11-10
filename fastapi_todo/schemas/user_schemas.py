from typing import List
from pydantic import BaseModel, EmailStr, ConfigDict

from schemas.todo_schemas import TodoSchema


class UserBase(BaseModel):
    email: EmailStr


class UserSchema(UserBase):
    f_name: str
    l_name: str

    model_config = ConfigDict(from_attributes=True)


class UserCreateSchema(UserSchema):
    password: str

    # Disable ORM parsing for incoming create requests
    model_config = ConfigDict(from_attributes=False)


class UserFullSchema(UserSchema):
    todos: List[TodoSchema]

    model_config = ConfigDict(from_attributes=True)
