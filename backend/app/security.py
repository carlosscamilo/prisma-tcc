import hashlib
import hmac
from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.config import settings

ALGORITHM = "HS256"

password_hash = PasswordHash.recommended()  # Argon2

# Usado para gastar o mesmo tempo quando o CPF não existe (evita descobrir CPFs cadastrados)
_HASH_FICTICIO = password_hash.hash("senha-ficticia")

# Cada token diz para que serve: um link de redefinição não pode ser usado como login e vice-versa
TIPO_ACESSO = "acesso"
TIPO_REDEFINICAO = "redefinicao"


def gerar_hash_senha(senha: str) -> str:
    return password_hash.hash(senha)


def verificar_senha(senha: str, senha_hash: str | None) -> bool:
    if senha_hash is None:
        password_hash.verify(senha, _HASH_FICTICIO)
        return False
    return password_hash.verify(senha, senha_hash)


# ---------- Token de acesso (login) ----------


def criar_token_acesso(usuario_id: int, lembrar: bool = False) -> tuple[str, int]:
    if lembrar:
        validade = timedelta(days=settings.remember_token_expire_days)
    else:
        validade = timedelta(minutes=settings.access_token_expire_minutes)
    agora = datetime.now(UTC)
    # iat com fração de segundo: comparado com senha_alterada_em, que tem microssegundos
    payload = {"sub": str(usuario_id), "tipo": TIPO_ACESSO, "iat": agora.timestamp(), "exp": agora + validade}
    token = jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM)
    return token, int(validade.total_seconds())


def ler_token_acesso(token: str) -> tuple[int, float] | None:
    """Devolve (usuario_id, emitido_em em segundos) ou None se o token não vale."""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM], options={"require": ["iat"]})
        if payload.get("tipo") != TIPO_ACESSO:
            return None
        return int(payload["sub"]), float(payload["iat"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        return None


def token_anterior_a_troca_de_senha(emitido_em: float, senha_alterada_em: datetime | None) -> bool:
    """Logins feitos antes da última troca de senha deixam de valer."""
    if senha_alterada_em is None:
        return False
    if senha_alterada_em.tzinfo is None:  # SQLite (testes) devolve sem fuso; tudo é gravado em UTC
        senha_alterada_em = senha_alterada_em.replace(tzinfo=UTC)
    return emitido_em < senha_alterada_em.timestamp()


# ---------- Token de redefinição de senha (link do e-mail) ----------


def _impressao_da_senha(senha_hash: str) -> str:
    """Resumo do hash atual da senha. Quando a senha muda, o resumo muda e todos os links
    já enviados param de valer: o link é de uso único sem precisar de tabela no banco."""
    return hmac.new(settings.secret_key.encode(), senha_hash.encode(), hashlib.sha256).hexdigest()[:32]


def criar_token_redefinicao(usuario_id: int, senha_hash: str) -> str:
    agora = datetime.now(UTC)
    payload = {
        "sub": str(usuario_id),
        "tipo": TIPO_REDEFINICAO,
        "senha": _impressao_da_senha(senha_hash),
        "iat": agora,
        "exp": agora + timedelta(minutes=settings.reset_token_expire_minutes),
    }
    return jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM)


def ler_token_redefinicao(token: str) -> tuple[int, str] | None:
    """Devolve (usuario_id, impressão da senha) ou None se o token não vale."""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])
        if payload.get("tipo") != TIPO_REDEFINICAO:
            return None
        return int(payload["sub"]), str(payload["senha"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        return None


def token_redefinicao_confere(impressao: str, senha_hash: str) -> bool:
    return hmac.compare_digest(impressao, _impressao_da_senha(senha_hash))
