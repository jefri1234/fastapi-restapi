from fastapi import FastAPI
from app.routers import users

app = FastAPI(title="Backend FastAPI")

app.include_router(users.router, prefix="/users", tags=["Users"])
