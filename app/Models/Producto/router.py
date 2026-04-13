from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.core.database import get_session
from app.Models.Producto import service
from app.Models.Producto.schema import (
    ProductCreate,
    ProductRead,
    ProductUpdate,
)

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductRead, status_code=201)
def create_product(
    product: ProductCreate, session: Session = Depends(get_session)
):
    return service.create_product(session, product)


@router.get("/", response_model=List[ProductRead])
def list_products(session: Session = Depends(get_session)):
    return service.get_products(session)


@router.get("/{product_id}", response_model=ProductRead)
def get_product(product_id: int, session: Session = Depends(get_session)):
    product = service.get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product


@router.patch("/{product_id}", response_model=ProductRead)
def update_product(
    product_id: int, data: ProductUpdate, session: Session = Depends(get_session)
):
    product = service.update_product(session, product_id, data)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, session: Session = Depends(get_session)):
    if not service.delete_product(session, product_id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")

