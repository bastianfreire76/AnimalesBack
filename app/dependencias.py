from fastapi import Depends, HTTPException, Request
from sqlmodel import Session

from app.database import get_session
from app.models.usuario import Usuario

def get_usuario_actual(request: Request, session: Session = Depends(get_session)) -> Usuario:
    usuario_id = request.session.get("usuario_id")
    usuario = session.get(Usuario, usuario_id) if usuario_id else None
    if usuario is None:
        raise HTTPException(status_code=401, detail="Debes iniciar sesión")
    return usuario