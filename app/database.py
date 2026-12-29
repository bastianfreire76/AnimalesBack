from sqlmodel import create_engine, Session


def get_session():
    with Session(engine) as session:
        yield session

#URL de la base de datos (cambiar al futuro), donde está la base?
DATABASE_URL = "sqlite:///adopcion.db"

#engine para comunicarse con la base de datos, abre conexiones y envía el SQL
engine = create_engine(DATABASE_URL, echo=True)