from __future__ import annotations
from typing import Optional

from pydantic import BaseModel, Field
from sqlmodel import SQLModel


class ProductBase(SQLModel):
    name: str
    price: float


class ProductCreate(ProductBase):
    pass


class ProductUpdate(SQLModel):
    name: Optional[str] = None
    price: Optional[float] = None


class ProductRead(ProductBase):
    id: int
