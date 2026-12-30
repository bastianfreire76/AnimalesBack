from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel
from app.routers import animales
from app.models import animal
from app.database import engine
import os
from starlette.middleware.sessions import SessionMiddleware
from app.routers import animales, auth


app = FastAPI(title="Adopción API")
app.add_middleware(SessionMiddleware, secret_key=os.environ["SESSION_SECRET"])
app.include_router(auth.router)
app.include_router(animales.router)

@app.get("/health")
def health():
    return {"status": "ok"}