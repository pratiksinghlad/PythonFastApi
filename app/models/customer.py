from sqlalchemy import Column, Integer, String, DateTime, Index
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base


class Customer(Base):
    __tablename__ = "Customers"

    Id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    Name = Column(String(255), nullable=False, index=True)
    City = Column(String(100), nullable=False, index=True)
    CreatedAt = Column(DateTime, nullable=False, default=func.now())
    UpdatedAt = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())

    # Relationships
    orders = relationship("Order", back_populates="customer")

    def __repr__(self):
        return f"<Customer(Id={self.Id}, Name='{self.Name}', City='{self.City}')>"
