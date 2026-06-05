from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.schemas.product_family import ProductFamilyCreate, ProductFamilyRead
from app.services import product_family_service

router = APIRouter(prefix="/product-families", tags=["Product Families"])


@router.get("", response_model=list[ProductFamilyRead])
async def get_product_families(db: AsyncSession = Depends(get_session)):
    return await product_family_service.get_product_families(db=db)


@router.post("", response_model=ProductFamilyRead, status_code=status.HTTP_201_CREATED)
async def create_product_family(data: ProductFamilyCreate, db: AsyncSession = Depends(get_session)):
    return await product_family_service.create_product_family(db=db, data=data)