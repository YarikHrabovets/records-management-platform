from uuid import UUID
from typing import Literal

from fastapi import HTTPException, status, UploadFile
from sqlalchemy import select, or_, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.product import Product, ProductStatus
from app.models.brand import Brand
from app.models.vendor import Vendor
from app.models.product_family import ProductFamily
from app.schemas.product import ProductListResponse
from app.services.cloudinary import upload_file


async def get_products(
    db: AsyncSession,
    search: str | None = None,
    brand_id: UUID | None = None,
    vendor_id: UUID | None = None,
    product_family_id: UUID | None = None,
    status_filter: ProductStatus | None = None,
    page: int = 1,
    limit: int = 10,
    sort_by: Literal["name", "sku", "inventory_quantity", "price", "status"] = "name",
    sort_order: Literal["asc", "desc"] = "asc"
) -> ProductListResponse:
    filters = []
    if search:
        search_value = f"%{search.strip()}%"
        filters.append(or_(
                Product.name.ilike(search_value),
                Product.sku.ilike(search_value),
                Product.description.ilike(search_value)
        ))

    if brand_id:
        filters.append(Product.brand_id == brand_id)

    if vendor_id:
        filters.append(Product.vendor_id == vendor_id)

    if product_family_id:
        filters.append(Product.product_family_id == product_family_id)

    if status_filter:
        filters.append(Product.status == status_filter)

    total_query = select(func.count(Product.id))

    if filters:
        total_query = total_query.where(*filters)

    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = (
        select(Product)
        .options(
            selectinload(Product.product_family),
            selectinload(Product.brand),
            selectinload(Product.vendor)
        )
    )

    if filters:
        query = query.where(*filters)

    sort_column = getattr(Product, sort_by)

    if sort_order == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    query = query.offset((page - 1) * limit).limit(limit)

    result = await db.execute(query)
    products = list(result.scalars().all())

    return ProductListResponse(
        items=products,
        total=total,
        page=page,
        limit=limit,
    )


async def create_product(
    db: AsyncSession,
    name: str,
    sku: str,
    description: str | None,
    inventory_quantity: int,
    price: int | None,
    status_value: ProductStatus,
    product_family_id: UUID | None,
    brand_id: UUID | None,
    vendor_id: UUID | None,
    image: UploadFile | None
) -> Product:
    result = await db.execute(select(Product).where(Product.sku == sku))
    existing_product = result.scalar_one_or_none()

    if existing_product:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product with this SKU already exists")

    if brand_id and not await db.get(Brand, brand_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Brand not found")

    if vendor_id and not await db.get(Vendor, vendor_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vendor not found")

    if product_family_id and not await db.get(ProductFamily, product_family_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product family not found")

    image_url = None

    if image:
        image_url = await upload_file(file=image, folder="records-management/products")

    product = Product(
        name=name,
        sku=sku,
        description=description,
        inventory_quantity=inventory_quantity,
        price=price,
        status=status_value,
        product_family_id=product_family_id,
        brand_id=brand_id,
        vendor_id=vendor_id,
        image_url=image_url,
    )

    db.add(product)
    await db.commit()
    await db.refresh(product)

    result = await db.execute(
        select(Product)
        .options(
            selectinload(Product.product_family),
            selectinload(Product.brand),
            selectinload(Product.vendor),
        )
        .where(Product.id == product.id)
    )

    return result.scalar_one()