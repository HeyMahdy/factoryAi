# models/supplier.py
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from factory_ai.config import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    lead_time_days = Column(Integer, nullable=False)

    products = relationship("Product", back_populates="supplier")
