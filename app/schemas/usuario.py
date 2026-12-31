from sqlmodel import SQLModel, Field


class UsuarioPerfil(SQLModel):
    id: int
    nombre: str
    apellido: str | None
    correo: str
    telefono: str | None
    info_contacto_adicional: str | None
    es_refugio: bool
    