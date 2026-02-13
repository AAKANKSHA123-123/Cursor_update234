"""Order Item Pydantic schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class OrderItemBase(BaseModel):
    """Base order item schema."""

    order_id: int = Field(..., description="Order ID")
    product_id: int = Field(..., description="Product ID")
    quantity: int = Field(..., gt=0, description="Item quantity (must be greater than 0)")
    price: float = Field(..., gt=0, description="Item price (must be greater than 0)")


class OrderItemCreate(BaseModel):
    """Schema for creating an order item."""

    product_id: int = Field(..., description="Product ID")
    quantity: int = Field(..., gt=0, description="Item quantity (must be greater than 0)")


class OrderItemUpdate(BaseModel):
    """Schema for updating an order item."""

    quantity: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)


class OrderItemResponse(OrderItemBase):
    """Schema for order item response."""

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        """Pydantic config."""

        from_attributes = True
