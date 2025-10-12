from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.config import settings
from database.database import engine
from models.models import Base
from routers import todos

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="A RESTful Todo API with FastAPI and SQLite",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# app.include_router(user.router)
app.include_router(todos.router)
# app.include_router(auth.router)


@app.get("/")
def health_check():
    return {"status": "ok"}
