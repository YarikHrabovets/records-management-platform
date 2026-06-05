from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product_family import ProductFamily
from app.schemas.product_family import ProductFamilyCreate


async def get_product_families(db: AsyncSession) -> list[ProductFamily]:
    result = await db.execute(select(ProductFamily).order_by(ProductFamily.name.asc()))
    return list(result.scalars().all())


async def create_product_family(db: AsyncSession, data: ProductFamilyCreate) -> ProductFamily:
    existing = await db.execute(select(ProductFamily).where(ProductFamily.name == data.name))

    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product family with this name already exists")

    product_family = ProductFamily(name=data.name)

    db.add(product_family)
    await db.commit()
    await db.refresh(product_family)

    return product_family