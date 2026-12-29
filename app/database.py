from sqlmodel import create_engine, Session
from dotenv import load_dotenv
import os

load_dotenv()

def get_session():
    with Session(engine) as session:
        yield session

DATABASE_URL = os.getenv("DATABASE_URL")
PASSWORD = os.getenv("PASSWORD")
DEBUG = os.getenv("DEBUG", "False")

#engine para comunicarse con la base de datos, abre conexiones y envía el SQL
engine = create_engine(DATABASE_URL, echo=True)