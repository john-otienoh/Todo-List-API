from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = (
    "sqlite+aiosqlite:///todos.db"
)

def get_engine():
    return create_async_engine(
        SQLALCHEMY_DATABASE_URL, echo=True
    )

AsyncSessionLocal = sessionmaker(
    autocommit=False,
    # autoflash=True,
    bind=get_engine(),
    class_=AsyncSession
)

async def get_db_session():
    async with AsyncSessionLocal as session:
        yield session

