from sqlalchemy import Column, Integer, String, DateTime, Numeric, Index
from sqlalchemy.sql import func
from app.db.database import Base


class Product(Base):
    __tablename__ = "Products"

    Id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    Name = Column(String(255), nullable=False, index=True)
    Price = Column(Numeric(10, 2), nullable=False)
    CreatedAt = Column(DateTime, nullable=False, default=func.now())
    UpdatedAt = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<Product(Id={self.Id}, Name='{self.Name}', Price={self.Price})>"
