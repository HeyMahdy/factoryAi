# models/product.py
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from factory_ai.config import Base
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    stock = Column(Integer, nullable=False)
    supplier = Column(String, nullable=False)
    cost_price = Column(Float, nullable=False)
    selling_price = Column(Float, nullable=False)


