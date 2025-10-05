from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from decimal import Decimal


class ProductBase(BaseModel):
    Name: str
    Price: Decimal


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    Name: Optional[str] = None
    Price: Optional[Decimal] = None


class ProductResponse(ProductBase):
    Id: int
    CreatedAt: datetime
    UpdatedAt: datetime

    model_config = ConfigDict(from_attributes=True)
