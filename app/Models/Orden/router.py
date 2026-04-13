from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlmodel import Session

from app.core.database import get_session
from app.Models.Orden import service
from app.Models.Orden.schema import OrderCreate
from app.Models.OrderItem.model import OrderItem
from app.Models.Producto.model import Product

router = APIRouter(prefix="/orders", tags=["orders"])


# Response models
class ProductRead(BaseModel):
    id: int
    name: str
    price: float


class OrderItemRead(BaseModel):
    product_id: int
    quantity: int
    unit_price: float


class OrderRead(BaseModel):
    id: int
    user_email: str
    total_amount: float
    items: List[OrderItemRead]


class OrderItemDetailRead(BaseModel):
    product: ProductRead
    quantity: int
    unit_price: float


class OrderDetailRead(BaseModel):
    id: int
    user_email: str
    total_amount: float
    items: List[OrderItemDetailRead]


class OrderListResponse(BaseModel):
    total: int
    data: List[OrderRead]


@router.post("/", response_model=OrderRead, status_code=201)
def create_order(
    order: OrderCreate, session: Session = Depends(get_session)
):
    try:
        created_order, items_data = service.create_order(session, order)
        return OrderRead(
            id=created_order.id,
            user_email=created_order.user_email,
            total_amount=created_order.total_amount,
            items=[OrderItemRead(**item) for item in items_data]
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/", response_model=OrderListResponse)
def list_orders(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1),
    session: Session = Depends(get_session)
):
    orders, total = service.get_orders(session, offset, limit)

    # Get items for each order
    orders_with_items = []
    for order in orders:
        items = service.get_order_items(session, order.id)
        items_read = [OrderItemRead(
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=item.unit_price
        ) for item in items]

        orders_with_items.append(OrderRead(
            id=order.id,
            user_email=order.user_email,
            total_amount=order.total_amount,
            items=items_read
        ))

    return OrderListResponse(total=total, data=orders_with_items)


@router.get("/{order_id}", response_model=OrderDetailRead)
def get_order(order_id: int, session: Session = Depends(get_session)):
    order = service.get_order(session, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Orden no encontrada")

    items = service.get_order_items(session, order_id)

    items_detail = []
    for item in items:
        product = session.get(Product, item.product_id)
        if product:
            items_detail.append(OrderItemDetailRead(
                product={"id": product.id, "name": product.name, "price": product.price},
                quantity=item.quantity,
                unit_price=item.unit_price
            ))

    return OrderDetailRead(
        id=order.id,
        user_email=order.user_email,
        total_amount=order.total_amount,
        items=items_detail
    )