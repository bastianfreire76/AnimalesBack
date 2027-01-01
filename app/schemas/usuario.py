from sqlmodel import SQLModel, Field


class UsuarioPerfil(SQLModel):
    id: int
    nombre: str
    apellido: str | None
    correo: str
    telefono: str | None
    info_contacto_adicional: str | None
    es_refugio: bool

class UsuarioPublico(SQLModel):
    nombre: str
    telefono: str | None
    info_contacto_adicional: str | None

class ActualizarUsuario(SQLModel):
    nombre: str = Field(default="", min_length=1, max_length=50)
    telefono: str | None = Field(default=None, max_length=20)
    info_contacto_adicional: str | None = Field(default=None, max_length=200)