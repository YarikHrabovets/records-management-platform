from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.brand import Brand
from app.schemas.brand import BrandCreate


async def get_brands(db: AsyncSession) -> list[Brand]:
    result = await db.execute(select(Brand).order_by(Brand.name.asc()))
    return list(result.scalars().all())


async def create_brand(db: AsyncSession, data: BrandCreate) -> Brand:
    result = await db.execute(select(Brand).where(Brand.name == data.name))
    existing_brand = result.scalar_one_or_none()

    if existing_brand:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Brand already exists")

    brand = Brand(name=data.name)

    db.add(brand)
    await db.commit()
    await db.refresh(brand)

    return brand