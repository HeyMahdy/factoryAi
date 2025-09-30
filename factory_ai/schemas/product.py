# schemas/product.py
from pydantic import BaseModel

class ProductBase(BaseModel):
    product_id: int
    name: str
    category: str
    stock: int
    supplier: str
    cost_price: float
    selling_price: float


class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True
