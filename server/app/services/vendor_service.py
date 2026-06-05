from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.vendor import Vendor
from app.schemas.vendor import VendorCreate


async def get_vendors(db: AsyncSession) -> list[Vendor]:
    result = await db.execute(select(Vendor).order_by(Vendor.name.asc()))
    return list(result.scalars().all())


async def create_vendor(db: AsyncSession, data: VendorCreate) -> Vendor:
    existing = await db.execute(select(Vendor).where(Vendor.name == data.name))

    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Vendor with this name already exists")

    vendor = Vendor(name=data.name)

    db.add(vendor)
    await db.commit()
    await db.refresh(vendor)

    return vendor