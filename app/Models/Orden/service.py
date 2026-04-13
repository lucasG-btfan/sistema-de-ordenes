from typing import List, Optional, Tuple

from sqlmodel import Session, select

from app.Models.Orden.model import Order
from app.Models.Orden.schema import OrderCreate
from app.Models.OrderItem.model import OrderItem
from app.Models.Producto.model import Product


def create_order(session: Session, data: OrderCreate) -> Tuple[Order, List[dict]]:
    """Create order with items. Returns (order, items_data)."""
    total_amount = 0.0
    items_data = []

    # Validate all products and calculate total
    for item in data.items:
        product = session.get(Product, item.product_id)
        if not product:
            raise ValueError(f"Producto no encontrado")

        item_total = product.price * item.quantity
        total_amount += item_total
        items_data.append({
            "product_id": item.product_id,
            "quantity": item.quantity,
            "unit_price": product.price
        })

    # Create order
    order = Order(user_email=data.user_email, total_amount=total_amount)
    session.add(order)
    session.commit()
    session.refresh(order)

    # Create order items
    created_items = []
    for item_data in items_data:
        order_item = OrderItem(order_id=order.id, **item_data)
        session.add(order_item)
        created_items.append(item_data)

    session.commit()

    return order, created_items


def get_orders(session: Session, offset: int = 0, limit: int = 10) -> Tuple[List[Order], int]:
    """Get paginated orders. Returns (orders, total_count)."""
    # Get total count
    count_stmt = select(Order)
    total = len(list(session.exec(count_stmt).all()))

    # Get paginated orders
    stmt = select(Order).offset(offset).limit(limit)
    orders = list(session.exec(stmt).all())

    return orders, total


def get_order(session: Session, order_id: int) -> Optional[Order]:
    """Get order by ID with order items loaded."""
    return session.get(Order, order_id)


def get_order_items(session: Session, order_id: int) -> List[OrderItem]:
    """Get all order items for an order."""
    stmt = select(OrderItem).where(OrderItem.order_id == order_id)
    return list(session.exec(stmt).all())