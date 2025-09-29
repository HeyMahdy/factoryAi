# schemas/supplier.py
from pydantic import BaseModel
from typing import List, Optional
from factory_ai.schemas.product import Product

class SupplierBase(BaseModel):
    supplier_id: str
    name: str
    location: str
    lead_time_days: int

class SupplierCreate(SupplierBase):
    pass

class Supplier(SupplierBase):
    id: int
    #products: Optional[List["Product"]] = []

    class Config:
        from_attributes = True
