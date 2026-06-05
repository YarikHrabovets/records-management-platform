from fastapi import APIRouter
from app.routes import brand, product, product_family, vendor

router = APIRouter()
router.include_router(brand.router)
router.include_router(product.router)
router.include_router(product_family.router)
router.include_router(vendor.router)