from datetime import UTC, datetime, timedelta
from urllib.parse import unquote

import jwt
import pytest

from app.config import settings
from app.routers import auth as rotas_auth
from app.security import ALGORITHM

USUARIO = {"nome": "Luciana Oliveira", "cpf": "529.982.247-25", "email": "luciana@exemplo.com", "senha": "senhaforte123"}


@pytest.fixture
def emails(monkeypatch):
    """Captura os e-mails em vez de enviar por SMTP."""
    enviados = []
    monkeypatch.setattr(rotas_auth, "enviar_link_redefinicao", lambda para, nome, link: enviados.append((para, nome, link)))
    rotas_auth.LIMITE_POR_CONTA.limpar()
    rotas_auth.LIMITE_POR_IP.limpar()
    yield enviados
    rotas_auth.LIMITE_POR_CONTA.limpar()
    rotas_auth.LIMITE_POR_IP.limpar()


@pytest.fixture
def usuario(client):
    assert client.post("/api/auth/cadastro", json=USUARIO).status_code == 201


def login(client, senha):
    return client.post("/api/auth/login", json={"cpf": USUARIO["cpf"], "senha": senha})


def pedir(client, cpf=USUARIO["cpf"]):
    return client.post("/api/auth/recuperar-senha", json={"cpf": cpf})


def token_do_link(link: str) -> str:
    assert link.startswith(f"{settings.frontend_url}/redefinir-senha#token=")
    return unquote(link.split("#token=", 1)[1])


def redefinir(client, token, senha="novasenha456"):
    return client.post("/api/auth/redefinir-senha", json={"token": token, "senha": senha})


def test_fluxo_completo(client, usuario, emails):
    resposta = pedir(client, "52998224725")  # sem máscara também vale
    assert resposta.status_code == 202
    assert resposta.json()["email_mascarado"] == "lu*****@exemplo.com"
    assert "lu*****@exemplo.com" in resposta.json()["mensagem"]
    assert USUARIO["email"] not in resposta.text  # o e-mail completo nunca aparece
    assert len(emails) == 1
    para, nome, link = emails[0]
    assert (para, nome) == (USUARIO["email"], USUARIO["nome"])

    assert redefinir(client, token_do_link(link)).status_code == 200
    assert login(client, "novasenha456").status_code == 200
    assert login(client, USUARIO["senha"]).status_code == 401


def test_cpf_sem_conta(client, usuario, emails):
    resposta = pedir(client, "111.444.777-35")  # CPF válido, mas sem cadastro
    assert resposta.status_code == 404
    assert resposta.json()["detail"] == rotas_auth.CPF_NAO_ENCONTRADO
    assert emails == []


def test_cpf_invalido(client, emails):
    resposta = pedir(client, "123.456.789-00")
    assert resposta.status_code == 422 and resposta.json()["detail"][0]["loc"][-1] == "cpf"


@pytest.mark.parametrize(
    "email, mascarado",
    [
        ("luciana@exemplo.com", "lu*****@exemplo.com"),
        ("ana@exemplo.com", "a*****@exemplo.com"),
        ("x@ufpe.br", "x*****@ufpe.br"),
        ("maria.silva@sub.dominio.com.br", "ma*****@sub.dominio.com.br"),
    ],
)
def test_mascarar_email(email, mascarado):
    assert rotas_auth.mascarar_email(email) == mascarado


def test_link_e_de_uso_unico(client, usuario, emails):
    pedir(client)
    pedir(client)
    primeiro, segundo = (token_do_link(e[2]) for e in emails)

    assert redefinir(client, primeiro).status_code == 200
    # trocar a senha invalida também os outros links já enviados
    for token in (primeiro, segundo):
        resposta = redefinir(client, token, "outrasenha789")
        assert resposta.status_code == 400 and resposta.json()["detail"] == rotas_auth.LINK_INVALIDO


def test_redefinir_derruba_logins_anteriores(client, usuario, emails):
    antigo = login(client, USUARIO["senha"]).json()["access_token"]
    assert client.get("/api/usuarios/me", headers={"Authorization": f"Bearer {antigo}"}).status_code == 200

    pedir(client)
    redefinir(client, token_do_link(emails[0][2]))

    assert client.get("/api/usuarios/me", headers={"Authorization": f"Bearer {antigo}"}).status_code == 401
    novo = login(client, "novasenha456").json()["access_token"]
    assert client.get("/api/usuarios/me", headers={"Authorization": f"Bearer {novo}"}).status_code == 200


def test_tokens_nao_servem_um_no_lugar_do_outro(client, usuario, emails):
    acesso = login(client, USUARIO["senha"]).json()["access_token"]
    assert redefinir(client, acesso).status_code == 400

    pedir(client)
    link = token_do_link(emails[0][2])
    assert client.get("/api/usuarios/me", headers={"Authorization": f"Bearer {link}"}).status_code == 401


def test_link_expirado_ou_adulterado(client, usuario, emails):
    pedir(client)
    token = token_do_link(emails[0][2])
    payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])

    payload["exp"] = datetime.now(UTC) - timedelta(seconds=1)
    expirado = jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM)
    adulterado = jwt.encode({**payload, "exp": datetime.now(UTC) + timedelta(hours=1)}, "outra-chave-com-pelo-menos-32-bytes!!", algorithm=ALGORITHM)

    for invalido in (expirado, adulterado, "lixo"):
        assert redefinir(client, invalido).status_code == 400
    assert login(client, USUARIO["senha"]).status_code == 200  # nada mudou


def test_nova_senha_segue_as_regras_do_cadastro(client, usuario, emails):
    pedir(client)
    token = token_do_link(emails[0][2])
    assert redefinir(client, token, "curta").status_code == 422
    assert redefinir(client, token, "x" * 129).status_code == 422
    assert redefinir(client, token, "valida123").status_code == 200  # o token não foi gasto pelas tentativas inválidas


def test_limite_por_conta(client, usuario, emails):
    for _ in range(5):
        assert pedir(client).status_code == 202
    assert len(emails) == 3  # os excedentes não enviam de novo


def test_limite_por_ip(client, emails):
    # também conta pedidos de CPF sem conta: é o que impede varrer CPFs
    respostas = [pedir(client, "111.444.777-35").status_code for _ in range(11)]
    assert respostas == [404] * 10 + [429]
