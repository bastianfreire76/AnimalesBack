from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel

from app import models
from app.database import engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(title="Adopción API", lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "ok"}