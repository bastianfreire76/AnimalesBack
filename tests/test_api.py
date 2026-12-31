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

def test_crear_animal(cliente):
    respuesta = cliente.post("/animales", json={
        "nombre": "Luna",
        "especie": "gato",
        "sexo": "HEMBRA",
    })
    assert respuesta.status_code == 201
    assert respuesta.json()["nombre"] == "Luna"