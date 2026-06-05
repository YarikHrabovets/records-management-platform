from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.schemas.vendor import VendorCreate, VendorRead
from app.services import vendor_service

router = APIRouter(prefix="/vendors", tags=["Vendors"])


@router.get("", response_model=list[VendorRead])
async def get_vendors(db: AsyncSession = Depends(get_session)):
    return await vendor_service.get_vendors(db=db)


@router.post("", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(data: VendorCreate, db: AsyncSession = Depends(get_session)):
    return await vendor_service.create_vendor(db=db, data=data)