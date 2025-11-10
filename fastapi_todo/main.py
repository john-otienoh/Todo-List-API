from fastapi import FastAPI
from contextlib import asynccontextmanager

from db import init_db
from views.todo_views import todo_router
from views.user_views import user_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.
    Runs setup tasks (like database initialization) on startup.
    """
    print("🔄 Initializing database...")
    await init_db()
    print("✅ Database ready.")
    yield
    print("👋 Shutting down application...")


app = FastAPI(
    title="Async ToDo API",
    version="1.0.0",
    description="A fully async ToDo API built with FastAPI, SQLAlchemy, and Pydantic v2.",
    lifespan=lifespan,
    openapi_url="/openapi.json",
)

# Register routers
app.include_router(user_router, prefix="/api/v1/users", tags=["Users"])
app.include_router(todo_router, prefix="/api/v1/todos", tags=["Todos"])
