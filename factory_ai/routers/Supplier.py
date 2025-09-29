from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from factory_ai.schemas.supplier import Supplier, SupplierCreate
from factory_ai.models.supplier import Supplier as SupplierModel
from factory_ai.config import get_db

router = APIRouter(prefix="/suppliers", tags=["Suppliers"])

@router.post("/", response_model=Supplier)
async def create_supplier(supplier: SupplierCreate, db: AsyncSession = Depends(get_db)):
    db_supplier = SupplierModel(
        supplier_id=supplier.supplier_id,
        name=supplier.name,
        location=supplier.location,
        lead_time_days=supplier.lead_time_days
    )
    db.add(db_supplier)
    await db.commit()
    await db.refresh(db_supplier)
    return db_supplier

@router.get("/", response_model=list[Supplier])
async def list_suppliers(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SupplierModel))
    suppliers = result.scalars().all()
    return suppliers

@router.get("/{supplier_id}", response_model=Supplier)
async def get_supplier(supplier_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SupplierModel).where(SupplierModel.id == supplier_id))
    supplier = result.scalar_one_or_none()
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier
