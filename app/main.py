from fastapi import FastAPI

from app.core.database import engine
from app.Models.Orden.model import Order
from app.Models.OrderItem.model import OrderItem
from app.Models.Producto.model import Product
from app.Models.Orden.router import router as orden_router
from app.Models.OrderItem.router import router as order_item_router
from app.Models.Producto.router import router as product_router

# Create tables
Order.metadata.create_all(bind=engine)
OrderItem.metadata.create_all(bind=engine)
Product.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(orden_router)
app.include_router(order_item_router)
app.include_router(product_router)


@app.get("/")
def read_root():
    return {"Hello": "World"}

