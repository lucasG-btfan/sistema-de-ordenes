from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.core.database import get_session
from app.Models.OrderItem import service
from app.Models.OrderItem.schema import (
    OrderItemCreate,
    OrderItemRead,
    OrderItemUpdate,
)

router = APIRouter(prefix="/order-items", tags=["order-items"])


@router.post("/", response_model=OrderItemRead, status_code=201)
def create_order_item(
    order_item: OrderItemCreate, session: Session = Depends(get_session)
):
    return service.create_order_item(session, order_item)


@router.get("/", response_model=List[OrderItemRead])
def list_order_items(session: Session = Depends(get_session)):
    return service.get_order_items(session)


@router.get("/{order_item_id}", response_model=OrderItemRead)
def get_order_item(order_item_id: int, session: Session = Depends(get_session)):
    order_item = service.get_order_item(session, order_item_id)
    if not order_item:
        raise HTTPException(status_code=404, detail="OrderItem no encontrado")
    return order_item


@router.patch("/{order_item_id}", response_model=OrderItemRead)
def update_order_item(
    order_item_id: int, data: OrderItemUpdate, session: Session = Depends(get_session)
):
    order_item = service.update_order_item(session, order_item_id, data)
    if not order_item:
        raise HTTPException(status_code=404, detail="OrderItem no encontrado")
    return order_item


@router.delete("/{order_item_id}", status_code=204)
def delete_order_item(order_item_id: int, session: Session = Depends(get_session)):
    if not service.delete_order_item(session, order_item_id):
        raise HTTPException(status_code=404, detail="OrderItem no encontrado")