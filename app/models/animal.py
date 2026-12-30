from datetime import date
from enum import Enum
from sqlmodel import SQLModel, Field

class Sexo(str, Enum):
    MACHO = "MACHO"
    HEMBRA = "HEMBRA"

class Animal(SQLModel, table=True):
    """Animal publicado para adopción"""
    id: int | None = Field(default=None, primary_key=True)
    id_publicador: int | None = Field(default=None,foreign_key="usuario.id") 
    nombre: str = Field(max_length=20)
    tamano: str | None = Field(max_length=10, default=None)
    descripcion: str | None = Field(default=None, max_length=500)
    especie: str = Field(max_length=30)
    raza: str | None = Field(default=None, max_length=50)
    sexo: Sexo
    fecha_nacimiento: date | None = None
    disponible: bool = True