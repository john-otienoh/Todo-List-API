from typing import Optional
from pydantic import BaseModel, ConfigDict


class TokenSchema(BaseModel):
    access_token: str
    token_type: str

    model_config = ConfigDict(from_attributes=True)


class TokenDataSchema(BaseModel):
    email: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
