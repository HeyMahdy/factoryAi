# schemas/product.py
from pydantic import BaseModel

class ProductBase(BaseModel):
    sku: str
    name: str
    category: str
    unit_of_measure: str
    supplier_id: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True
