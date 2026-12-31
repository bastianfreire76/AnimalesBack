import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.database import engine, get_session
from app.dependencias import get_usuario_actual
from app.main import app
from app.models import Usuario

@pytest.fixture
def session():
    with engine.connect() as conexion:
        transaccion = conexion.begin()
        with Session(bind=conexion, join_transaction_mode="create_savepoint") as session:
            yield session
        transaccion.rollback()   # deshace todo lo del test

@pytest.fixture
def cliente(session):
    usuario = Usuario(google_id="test", nombre="Test", correo="test@test.cl")
    session.add(usuario)
    session.commit()
    session.refresh(usuario)

    app.dependency_overrides[get_session] = lambda: session
    app.dependency_overrides[get_usuario_actual] = lambda: usuario
    yield TestClient(app)
    app.dependency_overrides.clear()