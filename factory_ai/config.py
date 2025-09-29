# factory_ai/db.py
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()  # load environment variables from .env

DATABASE_URL = os.getenv("DATABASE_URL","postgresql+asyncpg://neondb_owner:npg_LQSKAprb8GV0@ep-bitter-dream-ad67xszv-pooler.c-2.us-east-1.aws.neon.tech/neondb")
# Example PostgreSQL URL:
# DATABASE_URL = "postgresql+asyncpg://user:password@localhost/dbname"

# Create async engine
engine = create_async_engine(DATABASE_URL, echo=True, future=True)

# Create async session factory
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Base class for models
Base = declarative_base()

# Dependency to get async session for FastAPI routes
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
