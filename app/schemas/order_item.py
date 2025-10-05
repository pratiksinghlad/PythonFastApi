from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from decimal import Decimal


class OrderItemBase(BaseModel):
    ProductName: str
    Price: Decimal
    OrderId: int


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemUpdate(BaseModel):
    ProductName: Optional[str] = None
    Price: Optional[Decimal] = None
    OrderId: Optional[int] = None


class OrderItemResponse(OrderItemBase):
    Id: int
    CreatedAt: datetime
    UpdatedAt: datetime

    model_config = ConfigDict(from_attributes=True)
