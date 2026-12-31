import os
from authlib.integrations.starlette_client import OAuth
from fastapi import APIRouter, Request, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.models.usuario import Usuario
from fastapi.responses import RedirectResponse
from app.dependencias import get_usuario_actual
from app.schemas.usuario import UsuarioPerfil


router = APIRouter(prefix="/auth", tags=["auth"])


oauth = OAuth()
oauth.register(
    name="google",
    client_id=os.environ["GOOGLE_CLIENT_ID"],
    client_secret=os.environ["GOOGLE_CLIENT_SECRET"],
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
)


@router.get("/login")
async def login(request: Request):
    return await oauth.google.authorize_redirect(request, str(request.url_for("callback")))

@router.get("/callback")
async def callback(request: Request, session: Session = Depends(get_session)):
    token = await oauth.google.authorize_access_token(request)
    datos = token["userinfo"]

    # ¿ya existe?
    usuario = session.exec(
        select(Usuario).where(Usuario.google_id == datos["sub"])
    ).first()

    # si no, lo creo
    if not usuario:
        usuario = Usuario(
            google_id=datos["sub"],
            nombre=datos["given_name"],
            apellido=datos.get("family_name"),
            correo=datos["email"],
        )
        session.add(usuario)
        session.commit()
        session.refresh(usuario)

    request.session["usuario_id"] = usuario.id
    

    return RedirectResponse(url=os.getenv("FRONTEND_URL", "http://localhost:5173"))

@router.post("/logout", status_code=204)
def logout(request: Request):
    request.session.clear()

@router.get("/yo", response_model=UsuarioPerfil)
def info_usuario(usuario: Usuario = Depends(get_usuario_actual)):
    return usuario