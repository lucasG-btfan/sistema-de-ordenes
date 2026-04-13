from __future__ import annotations
from typing import Optional

from pydantic import BaseModel
from sqlmodel import SQLModel


class OrderItemBase(SQLModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemUpdate(SQLModel):
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None


class OrderItemRead(OrderItemBase):
    id: int
