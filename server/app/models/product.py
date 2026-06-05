from uuid import UUID, uuid4
from enum import Enum

from sqlalchemy import String, Integer, ForeignKey, Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ProductStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    DRAFT = "draft"


class Product(Base):
    __tablename__ = "products"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    sku: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    inventory_quantity: Mapped[int] = mapped_column(Integer, default=0)
    price: Mapped[int | None] = mapped_column(Integer, nullable=True)
    image_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    status: Mapped[ProductStatus] = mapped_column(SqlEnum(ProductStatus), default=ProductStatus.ACTIVE, nullable=False)

    product_family_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("product_families.id"),
        nullable=True
    )
    brand_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("brands.id"),
        nullable=True
    )
    vendor_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("vendors.id"),
        nullable=True
    )

    product_family: Mapped["ProductFamily | None"] = relationship(back_populates="products")
    brand: Mapped["Brand | None"] = relationship(back_populates="products")
    vendor: Mapped["Vendor | None"] = relationship(back_populates="products")