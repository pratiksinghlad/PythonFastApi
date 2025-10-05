from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.order_item import OrderItem
from app.schemas.order_item import OrderItemCreate, OrderItemUpdate


def get_order_item(db: Session, order_item_id: int) -> Optional[OrderItem]:
    return db.query(OrderItem).filter(OrderItem.Id == order_item_id).first()


def get_order_items(db: Session, skip: int = 0, limit: int = 100) -> List[OrderItem]:
    return db.query(OrderItem).offset(skip).limit(limit).all()


def get_order_items_by_order(db: Session, order_id: int, skip: int = 0, limit: int = 100) -> List[OrderItem]:
    return db.query(OrderItem).filter(OrderItem.OrderId == order_id).offset(skip).limit(limit).all()


def create_order_item(db: Session, order_item: OrderItemCreate) -> OrderItem:
    db_order_item = OrderItem(**order_item.model_dump())
    db.add(db_order_item)
    db.commit()
    db.refresh(db_order_item)
    return db_order_item


def update_order_item(db: Session, order_item_id: int, order_item: OrderItemUpdate) -> Optional[OrderItem]:
    db_order_item = get_order_item(db, order_item_id)
    if db_order_item:
        update_data = order_item.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_order_item, field, value)
        db.commit()
        db.refresh(db_order_item)
    return db_order_item


def delete_order_item(db: Session, order_item_id: int) -> bool:
    db_order_item = get_order_item(db, order_item_id)
    if db_order_item:
        db.delete(db_order_item)
        db.commit()
        return True
    return False
