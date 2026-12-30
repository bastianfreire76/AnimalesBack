from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel
from app.routers import animales
from app.models import animal
from app.database import engine



app = FastAPI(title="Adopción API")

app.include_router(animales.router)

@app.get("/health")
def health():
    return {"status": "ok"}