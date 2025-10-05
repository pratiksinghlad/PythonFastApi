from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Index
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base


class OrderItem(Base):
    __tablename__ = "OrderItems"

    Id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    ProductName = Column(String(255), nullable=False, index=True)
    Price = Column(Numeric(10, 2), nullable=False)
    OrderId = Column(Integer, ForeignKey("Orders.Id", ondelete="CASCADE"), nullable=False, index=True)
    CreatedAt = Column(DateTime, nullable=False, default=func.now())
    UpdatedAt = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())

    # Relationships
    order = relationship("Order", back_populates="order_items")

    def __repr__(self):
        return f"<OrderItem(Id={self.Id}, ProductName='{self.ProductName}', Price={self.Price}, OrderId={self.OrderId})>"
