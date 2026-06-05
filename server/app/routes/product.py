from uuid import UUID
from typing import Literal

from fastapi import APIRouter, Depends, Query, status, Form, File, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.models.product import ProductStatus
from app.schemas.product import ProductRead, ProductListResponse
from app.services import product_service

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", response_model=ProductListResponse)
async def get_products(
    search: str | None = Query(default=None, min_length=1),
    brand_id: UUID | None = Query(default=None),
    vendor_id: UUID | None = Query(default=None),
    product_family_id: UUID | None = Query(default=None),
    status_filter: ProductStatus | None = Query(default=None, alias="status"),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    sort_by: Literal["name", "sku", "inventory_quantity", "price", "status"] = "name",
    sort_order: Literal["asc", "desc"] = "asc",
    db: AsyncSession = Depends(get_session)
):
    return await product_service.get_products(
        db=db,
        search=search,
        brand_id=brand_id,
        vendor_id=vendor_id,
        product_family_id=product_family_id,
        status_filter=status_filter,
        page=page,
        limit=limit,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
async def create_product(
    name: str = Form(),
    sku: str = Form(),
    description: str | None = Form(default=None),
    inventory_quantity: int = Form(default=0),
    price: int | None = Form(default=None),
    status_value: ProductStatus = Form(default=ProductStatus.ACTIVE, alias="status"),
    product_family_id: UUID | None = Form(default=None),
    brand_id: UUID | None = Form(default=None),
    vendor_id: UUID | None = Form(default=None),
    image: UploadFile | None = File(default=None),
    db: AsyncSession = Depends(get_session)
):
    return await product_service.create_product(
        db=db,
        name=name,
        sku=sku,
        description=description,
        inventory_quantity=inventory_quantity,
        price=price,
        status_value=status_value,
        product_family_id=product_family_id,
        brand_id=brand_id,
        vendor_id=vendor_id,
        image=image,
    )