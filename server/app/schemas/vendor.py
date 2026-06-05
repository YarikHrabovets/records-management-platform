from uuid import UUID
from pydantic import Field
from app.schemas.base import AppSchema


class VendorCreate(AppSchema):
    name: str = Field(min_length=2, max_length=120)


class VendorRead(AppSchema):
    id: UUID
    name: str