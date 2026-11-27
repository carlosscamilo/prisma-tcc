from fastapi import APIRouter

from app.deps import UsuarioAtual
from app.models import Usuario
from app.schemas import UsuarioPublico

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.get("/me", response_model=UsuarioPublico)
def usuario_logado(usuario: UsuarioAtual) -> Usuario:
    return usuario
