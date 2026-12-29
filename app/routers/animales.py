from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.database import get_session
from app.models.animal import Animal
from app.schemas.animal import AnimalCrear, AnimalPublico

router = APIRouter(prefix="/animales", tags=["animales"])

@router.post("", response_model=AnimalPublico, status_code=201)
def crear_animal(datos: AnimalCrear, session: Session = Depends(get_session)):
    animal = Animal.model_validate(datos)  # schema → model
    session.add(animal)                    # lo prepara
    session.commit()                       # lo guarda
    session.refresh(animal)                # recarga los datos, con su id
    return animal

@router.get("",response_model = list[AnimalPublico], status_code = 200)
async def obtener_animales (session: Session = Depends(get_session)):

    return list(session.exec(select(Animal)).all())
