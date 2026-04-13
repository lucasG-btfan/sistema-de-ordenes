from typing import List, Optional

from sqlmodel import Session, select

from app.Models.Producto.model import Product
from app.Models.Producto.schema import ProductCreate, ProductUpdate


def create_product(session: Session, data: ProductCreate) -> Product:
    product = Product.model_validate(data)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def get_products(session: Session) -> List[Product]:
    stmt = select(Product)
    return list(session.exec(stmt).all())


def get_product(session: Session, product_id: int) -> Optional[Product]:
    return session.get(Product, product_id)


def update_product(
    session: Session, product_id: int, data: ProductUpdate
) -> Optional[Product]:
    product = session.get(Product, product_id)
    if not product:
        return None

    product_data = data.model_dump(exclude_unset=True)
    for key, value in product_data.items():
        setattr(product, key, value)

    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def delete_product(session: Session, product_id: int) -> bool:
    product = session.get(Product, product_id)
    if not product:
        return False

    session.delete(product)
    session.commit()
    return True
