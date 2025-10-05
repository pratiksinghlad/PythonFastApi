from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List


class CustomerBase(BaseModel):
    Name: str
    City: str


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    Name: Optional[str] = None
    City: Optional[str] = None


class CustomerResponse(CustomerBase):
    Id: int
    CreatedAt: datetime
    UpdatedAt: datetime

    model_config = ConfigDict(from_attributes=True)


class CustomerWithOrders(CustomerResponse):
    orders: List["OrderResponse"] = []

    model_config = ConfigDict(from_attributes=True)


# Avoid circular imports
from app.schemas.order import OrderResponse
CustomerWithOrders.model_rebuild()
