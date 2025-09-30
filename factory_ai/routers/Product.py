from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from factory_ai.schemas.product import Product, ProductCreate
from factory_ai.models.product import Product as ProductModel
from factory_ai.config import get_db

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=Product)
async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_db)):
    db_product = ProductModel(
        product_id=product.product_id,
        name=product.name,
        category=product.category,
        stock=product.stock,
        supplier=product.supplier,
        cost_price=product.cost_price,
        selling_price=product.selling_price,

    )
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product

@router.get("/", response_model=list[Product])
async def list_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ProductModel))
    products = result.scalars().all()
    return products

@router.get("/{product_id}", response_model=Product)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ProductModel).where(ProductModel.id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
