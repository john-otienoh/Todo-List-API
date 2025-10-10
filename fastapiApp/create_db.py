from database.database import AsyncSessionLocal, get_db_session, get_engine
from contextlib import asynccontextmanager
from models.models import Base
from fastapi import FastAPI

# Initialize a database connection
@asynccontextmanager
async def lifespan(app: FastAPI):
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        yield
    await engine.dispose()
