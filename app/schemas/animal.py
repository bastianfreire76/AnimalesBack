from datetime import date
from sqlmodel import SQLModel, Field
from app.models.animal import Sexo

class AnimalCrear(SQLModel):
    nombre: str = Field(min_length = 1,max_length=20)
    descripcion: str | None = Field(default=None, max_length=500)
    especie: str = Field(min_length = 1,max_length=30)
    raza: str | None = Field(default=None, max_length=50)
    sexo: Sexo
    fecha_nacimiento: date | None = None

# class AnimalPublico(SQLModel):


class AnimalPublico(AnimalCrear):
    id: int
    disponible: bool