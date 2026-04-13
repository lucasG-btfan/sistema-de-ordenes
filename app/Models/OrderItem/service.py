from typing import List, Optional

from sqlmodel import Session, select

from app.Models.OrderItem.model import OrderItem
from app.Models.OrderItem.schema import OrderItemCreate, OrderItemUpdate


def create_order_item(session: Session, data: OrderItemCreate) -> OrderItem:
    order_item = OrderItem.model_validate(data)
    session.add(order_item)
    session.commit()
    session.refresh(order_item)
    return order_item


def get_order_items(session: Session) -> List[OrderItem]:
    stmt = select(OrderItem)
    return list(session.exec(stmt).all())


def get_order_item(session: Session, order_item_id: int) -> Optional[OrderItem]:
    return session.get(OrderItem, order_item_id)


def update_order_item(
    session: Session, order_item_id: int, data: OrderItemUpdate
) -> Optional[OrderItem]:
    order_item = session.get(OrderItem, order_item_id)
    if not order_item:
        return None

    order_item_data = data.model_dump(exclude_unset=True)
    for key, value in order_item_data.items():
        setattr(order_item, key, value)

    session.add(order_item)
    session.commit()
    session.refresh(order_item)
    return order_item


def delete_order_item(session: Session, order_item_id: int) -> bool:
    order_item = session.get(OrderItem, order_item_id)
    if not order_item:
        return False

    session.delete(order_item)
    session.commit()
    return True