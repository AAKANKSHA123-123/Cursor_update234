"""Order Pydantic schemas."""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from app.models.order import OrderStatus
from app.schemas.order_item import OrderItemResponse


class OrderBase(BaseModel):
    """Base order schema."""

    order_date: date = Field(..., description="Order date")
    total_amount: float = Field(0.0, ge=0, description="Total order amount")
    status: OrderStatus = Field(OrderStatus.PENDING, description="Order status")


class OrderCreate(BaseModel):
    """Schema for creating an order."""

    order_date: Optional[date] = Field(None, description="Order date (defaults to today)")
    order_items: List[dict] = Field(..., description="List of order items with product_id and quantity")


class OrderUpdate(BaseModel):
    """Schema for updating an order."""

    order_date: Optional[date] = None
    total_amount: Optional[float] = Field(None, ge=0)
    status: Optional[OrderStatus] = None


class OrderResponse(OrderBase):
    """Schema for order response."""

    id: int
    order_items: List[OrderItemResponse] = Field(default_factory=list)
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        """Pydantic config."""

        from_attributes = True
