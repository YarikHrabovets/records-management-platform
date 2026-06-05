from uuid import UUID
from pydantic import Field
from app.schemas.base import AppSchema


class BrandCreate(AppSchema):
    name: str = Field(min_length=2, max_length=120)


class BrandRead(AppSchema):
    id: UUID
    name: str