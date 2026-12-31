from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"status": "ok"}

def test_yo_sin_sesion():
    respuesta = client.get("/auth/yo")
    assert respuesta.status_code == 401

