from fastapi import APIRouter, Depends, HTTPException, Request
from sqlmodel import Session, select

from app.database import get_session
from app.models.animal import Animal
from app.models.usuario import Usuario
from app.dependencias import get_usuario_actual
from app.schemas.animal import AnimalCrear, AnimalPublico

router = APIRouter(prefix="/animales", tags=["animales"])

@router.post("", response_model=AnimalPublico, status_code=201)
def crear_animal(datos: AnimalCrear, session: Session = Depends(get_session), usuario: Usuario = Depends(get_usuario_actual)):    
    animal = Animal.model_validate(datos, update={"id_publicador": usuario.id})
    session.add(animal)                    # lo prepara
    session.commit()                       # lo guarda
    session.refresh(animal)                # recarga los datos, con su id
    return animal

@router.get("",response_model = list[AnimalPublico], status_code = 200)
def obtener_animales (session: Session = Depends(get_session)):
    return list(session.exec(select(Animal)).all())

@router.get("/mios", response_model=list[AnimalPublico])
def obtener_animales_mios(session: Session = Depends(get_session),usuario: Usuario = Depends(get_usuario_actual)):
     id_actual = usuario.id
     consulta = select(Animal).where(Animal.id_publicador == id_actual)
     return session.exec(consulta).all()

@router.get("/{id}",response_model=AnimalPublico)
def obtener_animal_por_id(id: int ,session: Session = Depends(get_session)):
    animal = session.get(Animal, id)
    if not animal:
        raise HTTPException(status_code=404, detail="El animal no se ha encontrado")
    return animal

