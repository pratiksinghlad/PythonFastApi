from sqlalchemy import Column, Integer, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base


class Order(Base):
    __tablename__ = "Orders"

    Id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    OrderDate = Column(DateTime, nullable=False, index=True)
    CustomerId = Column(Integer, ForeignKey("Customers.Id", ondelete="RESTRICT"), nullable=False, index=True)
    CreatedAt = Column(DateTime, nullable=False, default=func.now())
    UpdatedAt = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())

    # Relationships
    customer = relationship("Customer", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Order(Id={self.Id}, OrderDate={self.OrderDate}, CustomerId={self.CustomerId})>"
