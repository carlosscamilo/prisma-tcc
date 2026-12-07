from datetime import UTC, datetime
from urllib.parse import quote

from fastapi import APIRouter, BackgroundTasks, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.config import settings
from app.cpf import somente_digitos
from app.deps import DbSession, exigir_coleta_aberta
from app.envio_email import enviar_link_redefinicao
from app.limite import Limitador
from app.models import Usuario
from app.schemas import (
    LinkEnviado,
    Mensagem,
    NovaSenha,
    PedidoRedefinicao,
    TokenResposta,
    UsuarioCadastro,
    UsuarioLogin,
    UsuarioPublico,
)
from app.security import (
    criar_token_acesso,
    criar_token_redefinicao,
    gerar_hash_senha,
    ler_token_redefinicao,
    token_redefinicao_confere,
    verificar_senha,
)

router = APIRouter(prefix="/auth", tags=["Autenticação"])

# Recuperação de senha: no máximo 3 e-mails por conta e 10 pedidos por IP a cada 15 minutos.
# O limite por IP é o que impede testar CPFs em massa para descobrir quem tem conta.
LIMITE_POR_CONTA = Limitador(maximo=3, janela_segundos=15 * 60)
LIMITE_POR_IP = Limitador(maximo=10, janela_segundos=15 * 60)

CPF_NAO_ENCONTRADO = "Não encontramos uma conta com este CPF."


def mascarar_email(email: str) -> str:
    """Mostra o começo do usuário e o domínio inteiro: "luciana@exemplo.com" → "lu*****@exemplo.com".
    O número de asteriscos é fixo para não revelar o tamanho do endereço."""
    usuario, dominio = email.rsplit("@", 1)
    visiveis = 1 if len(usuario) <= 3 else 2
    return f"{usuario[:visiveis]}*****@{dominio}"


def ip_do_cliente(request: Request) -> str:
    """IP de quem fez o pedido. Atrás de um proxy, vem do cabeçalho configurado em
    CABECALHO_IP_REAL; sem isso, todos os pedidos teriam o IP do proxy e dividiriam o limite."""
    if settings.cabecalho_ip_real:
        ip = request.headers.get(settings.cabecalho_ip_real, "").strip()
        if ip:
            return ip
    return request.client.host if request.client else "desconhecido"


LINK_INVALIDO = "Este link é inválido, expirou ou já foi usado. Peça um novo."


@router.post("/cadastro", response_model=UsuarioPublico, status_code=status.HTTP_201_CREATED)
def cadastrar(dados: UsuarioCadastro, db: DbSession) -> Usuario:
    exigir_coleta_aberta()
    if db.scalar(select(Usuario).where(Usuario.cpf == dados.cpf)):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="CPF já cadastrado.")
    if db.scalar(select(Usuario).where(Usuario.email == dados.email)):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="E-mail já cadastrado.")

    usuario = Usuario(
        nome=dados.nome,
        cpf=dados.cpf,
        email=dados.email,
        senha_hash=gerar_hash_senha(dados.senha),
    )
    db.add(usuario)
    try:
        db.commit()
    except IntegrityError:  # cadastro simultâneo com o mesmo CPF/e-mail
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="CPF ou e-mail já cadastrado.")
    db.refresh(usuario)
    return usuario


@router.post("/login", response_model=TokenResposta)
def login(dados: UsuarioLogin, db: DbSession) -> TokenResposta:
    usuario = db.scalar(select(Usuario).where(Usuario.cpf == somente_digitos(dados.cpf)))

    if not verificar_senha(dados.senha, usuario.senha_hash if usuario else None):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="CPF ou senha inválidos.")

    token, expira_em = criar_token_acesso(usuario.id, lembrar=dados.lembrar)
    return TokenResposta(
        access_token=token,
        expires_in=expira_em,
        usuario=UsuarioPublico.model_validate(usuario),
    )


@router.post(
    "/recuperar-senha",
    response_model=LinkEnviado,
    status_code=status.HTTP_202_ACCEPTED,
    responses={404: {"description": CPF_NAO_ENCONTRADO}, 429: {"description": "Muitos pedidos"}},
)
def recuperar_senha(
    dados: PedidoRedefinicao, request: Request, db: DbSession, tarefas: BackgroundTasks
) -> LinkEnviado:
    """Recebe o CPF e envia o link para o e-mail da conta, devolvendo o e-mail mascarado
    (a pessoa pode não lembrar qual cadastrou). CPF sem conta → 404."""
    if not LIMITE_POR_IP.permitir(ip_do_cliente(request)):
        raise HTTPException(
            status.HTTP_429_TOO_MANY_REQUESTS, detail="Muitos pedidos. Tente novamente em alguns minutos."
        )

    usuario = db.scalar(select(Usuario).where(Usuario.cpf == dados.cpf))
    if usuario is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=CPF_NAO_ENCONTRADO)

    # Passou do limite da conta: responde igual, sem enviar de novo (evita lotar a caixa de alguém)
    if LIMITE_POR_CONTA.permitir(str(usuario.id)):
        token = criar_token_redefinicao(usuario.id, usuario.senha_hash)
        # O token vai no fragmento (#): o navegador não o envia ao servidor do frontend nem o
        # grava em logs de acesso ou no cabeçalho Referer
        link = f"{settings.frontend_url.rstrip('/')}/redefinir-senha#token={quote(token)}"
        tarefas.add_task(enviar_link_redefinicao, usuario.email, usuario.nome, link)

    mascarado = mascarar_email(usuario.email)
    return LinkEnviado(
        mensagem=f"Enviamos um link para {mascarado}. Ele vale por "
        f"{settings.reset_token_expire_minutes} minutos.",
        email_mascarado=mascarado,
    )


@router.post("/redefinir-senha", response_model=Mensagem)
def redefinir_senha(dados: NovaSenha, db: DbSession) -> Mensagem:
    """Troca a senha com o token do link. O link deixa de valer (a senha mudou) e todos os
    logins abertos da conta caem (ver senha_alterada_em)."""
    lido = ler_token_redefinicao(dados.token)
    usuario = db.get(Usuario, lido[0], with_for_update=True) if lido else None
    if usuario is None or not token_redefinicao_confere(lido[1], usuario.senha_hash):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=LINK_INVALIDO)

    usuario.senha_hash = gerar_hash_senha(dados.senha)
    usuario.senha_alterada_em = datetime.now(UTC)
    db.commit()
    return Mensagem(mensagem="Senha alterada. Entre com a nova senha.")
