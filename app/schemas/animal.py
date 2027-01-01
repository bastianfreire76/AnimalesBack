from datetime import date
from sqlmodel import SQLModel, Field
from app.models.animal import Sexo

class AnimalBase(SQLModel):
    nombre: str = Field(min_length = 1,max_length=20)
    descripcion: str | None = Field(default=None, max_length=500)
    tamano: str | None = Field(default=None, max_length=10)
    especie: str = Field(min_length = 1,max_length=30)
    raza: str | None = Field(default=None, max_length=50)
    sexo: Sexo
    fecha_nacimiento: date | None = None

class AnimalCrear(AnimalBase):  # Lo que recibe la API
    pass

class AnimalPublico(AnimalBase): # Lo que manda la API 
    id: int
    disponible: bool
    id_publicador: int

class animalActualizar(SQLModel):
    disponible: bool = False


