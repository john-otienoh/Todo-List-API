from pydantic import BaseModel, ConfigDict


class TodoBaseSchema(BaseModel):
    text: str
    completed: bool = False


class TodoSchema(TodoBaseSchema):
    owner_id: int

    model_config = ConfigDict(from_attributes=True)


class TodoResponseSchema(TodoSchema):
    id: int

    model_config = ConfigDict(from_attributes=True)


class TodoUpdateSchema(TodoBaseSchema):
    id: int

    model_config = ConfigDict(from_attributes=True)
