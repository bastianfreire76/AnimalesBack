from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel
from app.routers import animales
from app.models import animal
from app.database import engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(title="Adopción API", lifespan=lifespan)

app.include_router(animales.router)

@app.get("/health")
def health():
    return {"status": "ok"}