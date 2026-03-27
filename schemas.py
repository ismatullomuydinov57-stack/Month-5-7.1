from pydantic import BaseModel
from typing import Optional


class CreateCategory(BaseModel):
    name: str


class ResponseCategory(CreateCategory):
    id: int

    class Config:
        from_attributes = True


class CreateNew(BaseModel):
    name: str
    summery: str
    picture: Optional[str] = None
    video: Optional[str] = None
    category_id: int


class ResponseNew(CreateNew):
    id: int

    class Config:
        from_attributes = True