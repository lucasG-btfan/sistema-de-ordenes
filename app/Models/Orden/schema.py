from __future__ import annotations
from typing import List, TYPE_CHECKING

from pydantic import BaseModel, Field, field_validator


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

    @field_validator("quantity")
    @classmethod
    def quantity_must_be_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("Input should be greater than 0")
        return v


class OrderCreate(BaseModel):
    user_email: str
    items: List[OrderItemCreate]