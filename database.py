import os

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

# SQLALCHEMY_DATABASE_URI = "postgresql+asyncpg://fastapi:my_password@local-fastapi-db:5432/fastapi"
SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")

engine = create_async_engine(SQLALCHEMY_DATABASE_URI, echo=True)
AsyncSessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
