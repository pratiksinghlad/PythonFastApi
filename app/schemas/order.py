from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List


class OrderBase(BaseModel):
    OrderDate: datetime
    CustomerId: int


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    OrderDate: Optional[datetime] = None
    CustomerId: Optional[int] = None


class OrderResponse(OrderBase):
    Id: int
    CreatedAt: datetime
    UpdatedAt: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderWithItems(OrderResponse):
    order_items: List["OrderItemResponse"] = []

    model_config = ConfigDict(from_attributes=True)


# Avoid circular imports
from app.schemas.order_item import OrderItemResponse
OrderWithItems.model_rebuild()
