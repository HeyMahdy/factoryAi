from fastapi import FastAPI
from factory_ai.routers import Supplier, Product

app = FastAPI(title="Factory AI API", version="0.1.0")

# Include routers
app.include_router(Supplier.router)
app.include_router(Product.router)

@app.get("/")
async def root():
    return {"message": "Factory AI API is running ⚙️🚀"}