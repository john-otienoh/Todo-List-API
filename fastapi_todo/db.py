# db.py
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base

DATABASE_URL = "sqlite+aiosqlite:///./todos.db"

# Create async engine
engine = create_async_engine(DATABASE_URL, echo=True, future=True)

# Async session factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession,
)

# Base class for all ORM models
Base = declarative_base()


async def init_db() -> None:
    """
    Initialize database by creating all tables asynchronously.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_db() -> AsyncSession:
    """
    Dependency for getting an async DB session.
    Ensures proper cleanup after use.
    """
    async with AsyncSessionLocal() as session:
        yield session
