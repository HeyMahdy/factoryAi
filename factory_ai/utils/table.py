import asyncio
from factory_ai.config import Base, engine
from factory_ai.models import product, supplier

async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

asyncio.run(init_models())