from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.schemas.order_item import OrderItemCreate, OrderItemUpdate, OrderItemResponse
from app.crud import order_item as crud_order_item

router = APIRouter()


@router.get("/", response_model=List[OrderItemResponse])
def read_order_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all order items.
    """
    order_items = crud_order_item.get_order_items(db, skip=skip, limit=limit)
    return order_items


@router.get("/{order_item_id}", response_model=OrderItemResponse)
def read_order_item(order_item_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific order item by ID.
    """
    order_item = crud_order_item.get_order_item(db, order_item_id=order_item_id)
    if order_item is None:
        raise HTTPException(status_code=404, detail="Order item not found")
    return order_item


@router.get("/order/{order_id}", response_model=List[OrderItemResponse])
def read_order_items_by_order(order_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve order items by order ID.
    """
    order_items = crud_order_item.get_order_items_by_order(db, order_id=order_id, skip=skip, limit=limit)
    return order_items


@router.post("/", response_model=OrderItemResponse, status_code=status.HTTP_201_CREATED)
def create_order_item(order_item: OrderItemCreate, db: Session = Depends(get_db)):
    """
    Create a new order item.
    """
    return crud_order_item.create_order_item(db=db, order_item=order_item)


@router.put("/{order_item_id}", response_model=OrderItemResponse)
def update_order_item(order_item_id: int, order_item: OrderItemUpdate, db: Session = Depends(get_db)):
    """
    Update an order item.
    """
    db_order_item = crud_order_item.update_order_item(db, order_item_id=order_item_id, order_item=order_item)
    if db_order_item is None:
        raise HTTPException(status_code=404, detail="Order item not found")
    return db_order_item


@router.delete("/{order_item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order_item(order_item_id: int, db: Session = Depends(get_db)):
    """
    Delete an order item.
    """
    success = crud_order_item.delete_order_item(db, order_item_id=order_item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Order item not found")
    return None
