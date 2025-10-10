from fastapi import FastAPI
from create_db import lifespan
from routes.user import user_routes
from config.config import settings

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"message": "Welcome to TODO CRUD API"}

@app.get('/healthcheck')
async def health_check():	    
    return {'status':'ok 👍 '}

# app.include_router(entry_routes)  # Include entry routes in the app
app.include_router(user_routes)