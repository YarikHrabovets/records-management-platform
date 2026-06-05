from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.schemas.brand import BrandCreate, BrandRead
from app.services import brand_service

router = APIRouter(prefix="/brands", tags=["Brands"])


@router.get("", response_model=list[BrandRead])
async def get_brands(db: AsyncSession = Depends(get_session)):
    return await brand_service.get_brands(db)


@router.post("", response_model=BrandRead, status_code=status.HTTP_201_CREATED)
async def create_brand(data: BrandCreate, db: AsyncSession = Depends(get_session)):
    return await brand_service.create_brand(db=db, data=data)