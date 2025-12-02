from fastapi import APIRouter
from app.api.v1.endpoints import customers, products, orders, order_items, mcp

api_router = APIRouter()

api_router.include_router(customers.router, prefix="/customers", tags=["customers"])
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(orders.router, prefix="/orders", tags=["orders"])
api_router.include_router(order_items.router, prefix="/order-items", tags=["order-items"])
api_router.include_router(mcp.router, prefix="/mcp", tags=["mcp"])
