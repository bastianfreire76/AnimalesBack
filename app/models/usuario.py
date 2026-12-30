from sqlmodel import SQLModel, Field
class Usuario(SQLModel, table=True):
    id: int | None = Field(default=None,primary_key=True)
    google_id: str = Field(unique=True, index=True)
    nombre: str = Field(max_length=50)
    apellido: str | None = Field(default=None,max_length=50)
    correo: str = Field(unique=True)
    telefono: str | None = Field(default=None)
    info_contacto_adicional: str | None = Field(default=None)
    es_refugio: bool = Field(default=False)
