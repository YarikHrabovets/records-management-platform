from uuid import UUID
from pydantic import Field

from app.models.product import ProductStatus
from app.schemas.base import AppSchema
from app.schemas.brand import BrandRead
from app.schemas.vendor import VendorRead
from app.schemas.product_family import ProductFamilyRead


class ProductRead(AppSchema):
    id: UUID
    name: str
    sku: str
    description: str | None
    inventory_quantity: int
    price: int | None
    image_url: str | None
    status: ProductStatus
    product_family_id: UUID | None
    brand_id: UUID | None
    vendor_id: UUID | None
    product_family: ProductFamilyRead | None = None
    brand: BrandRead | None = None
    vendor: VendorRead | None = None


class ProductListResponse(AppSchema):
    items: list[ProductRead]
    total: int
    page: int
    limit: int