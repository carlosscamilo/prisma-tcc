from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import Usuario
from app.security import ler_token_acesso, token_anterior_a_troca_de_senha

bearer = HTTPBearer(auto_error=False)

DbSession = Annotated[Session, Depends(get_db)]


def get_usuario_atual(
    db: DbSession,
    credenciais: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> Usuario:
    nao_autenticado = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não autenticado.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if credenciais is None:
        raise nao_autenticado

    lido = ler_token_acesso(credenciais.credentials)
    if lido is None:
        raise nao_autenticado
    usuario_id, emitido_em = lido
    usuario = db.get(Usuario, usuario_id)
    # Depois de redefinir a senha, os logins anteriores (ex.: de quem descobriu a senha) caem
    if usuario is None or token_anterior_a_troca_de_senha(emitido_em, usuario.senha_alterada_em):
        raise nao_autenticado
    return usuario


UsuarioAtual = Annotated[Usuario, Depends(get_usuario_atual)]


def exigir_coleta_aberta() -> None:
    """Depois do fim da coleta (COLETA_ENCERRADA=true), nada mais é cadastrado nem respondido."""
    if settings.coleta_encerrada:
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="A coleta de respostas da pesquisa foi encerrada.")
