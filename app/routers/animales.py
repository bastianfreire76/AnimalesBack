from fastapi import APIRouter, Depends, HTTPException, Request
from sqlmodel import Session, select

from app.database import get_session
from app.models.animal import Animal
from app.models.usuario import Usuario
from app.dependencias import get_usuario_actual
from app.schemas.animal import AnimalCrear, AnimalPublico, animalActualizar
from app.schemas.usuario import ActualizarUsuario, UsuarioPerfil, UsuarioPublico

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


@router.patch("/yo", response_model=UsuarioPerfil)
def actualizar_usuario(
    datos: ActualizarUsuario,
    session: Session = Depends(get_session),
    usuario: Usuario = Depends(get_usuario_actual),
):
    cambios = datos.model_dump(exclude_unset=True)
    usuario.sqlmodel_update(cambios)
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario

@router.get("/{id}",response_model=AnimalPublico)
def obtener_animal_por_id(id: int ,session: Session = Depends(get_session)):
    animal = session.get(Animal, id)
    if not animal:
        raise HTTPException(status_code=404, detail="El animal no se ha encontrado")
    return animal

@router.get("/{animal_id}/contacto",response_model=UsuarioPublico)
def obtener_contacto_animal(animal_id: int, session: Session = Depends(get_session)):
    animal = session.get(Animal, animal_id)
    if animal is None:
        raise HTTPException(status_code=404,detail="Animal no existe")
    return session.get(Usuario, animal.id_publicador)

@router.patch("/{animal_id}",response_model=AnimalPublico)
def actualizar_estado_animal(animal_id:int,datos: animalActualizar,session: Session = Depends(get_session), usuario: Usuario = Depends(get_usuario_actual)):
    
    animal = session.get(Animal,animal_id)
    if not animal:
        raise HTTPException(status_code=404, detail="Animal no encontrado")

    usuario_actual_id = usuario.id
    usuario_adoptante_id = animal.id_publicador

    if usuario_actual_id != usuario_adoptante_id:
        raise HTTPException(status_code=403,detail="No puede cambiar el estado un animal que no le pertenece.")

    cambios = datos.model_dump(exclude_unset=True)
    animal.sqlmodel_update(cambios)
    session.add(animal)
    session.commit()
    session.refresh(animal)

    return animal


