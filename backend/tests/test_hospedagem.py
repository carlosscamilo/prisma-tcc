"""Ajustes para rodar hospedado (Railway): e-mail pelo Brevo, endereço do banco e IP atrás do proxy."""

import httpx
import pytest
from starlette.datastructures import Headers

from app import envio_email
from app.config import Settings, settings
from app.routers import auth as rotas_auth


class RespostaFalsa:
    def __init__(self, status: int):
        self.status_code = status

    def raise_for_status(self):
        if self.status_code >= 400:
            raise httpx.HTTPStatusError("erro", request=httpx.Request("POST", envio_email.URL_BREVO), response=None)


@pytest.fixture
def brevo(monkeypatch):
    """Liga o envio pelo Brevo e captura as chamadas em vez de acessar a internet."""
    chamadas = []
    resposta = {"status": 201}

    def post(url, json, headers, timeout):
        chamadas.append({"url": url, "json": json, "headers": headers})
        return RespostaFalsa(resposta["status"])

    monkeypatch.setattr(settings, "brevo_api_key", "chave-de-teste")
    monkeypatch.setattr(settings, "email_remetente", "Pesquisa Prisma <contato@exemplo.com>")
    monkeypatch.setattr(envio_email.httpx, "post", post)
    monkeypatch.setattr(envio_email, "_enviar_smtp", lambda *a: pytest.fail("não deveria usar SMTP"))
    return chamadas, resposta


def test_envia_pelo_brevo_quando_ha_chave(brevo):
    chamadas, _ = brevo
    envio_email.enviar_link_redefinicao("luciana@exemplo.com", "Luciana Oliveira", "https://site/redefinir#token=x")

    assert len(chamadas) == 1
    chamada = chamadas[0]
    assert chamada["url"] == "https://api.brevo.com/v3/smtp/email"
    assert chamada["headers"]["api-key"] == "chave-de-teste"
    corpo = chamada["json"]
    assert corpo["sender"] == {"name": "Pesquisa Prisma", "email": "contato@exemplo.com"}
    assert corpo["to"] == [{"email": "luciana@exemplo.com"}]
    assert corpo["subject"] == "Redefinição de senha"
    assert "https://site/redefinir#token=x" in corpo["textContent"]
    assert "Olá, Luciana." in corpo["textContent"]
    assert "htmlContent" in corpo


def test_falha_do_brevo_vai_para_o_log_sem_o_link(brevo, caplog):
    _, resposta = brevo
    resposta["status"] = 401  # chave inválida
    envio_email.enviar_link_redefinicao("luciana@exemplo.com", "Luciana", "https://site/redefinir#token=segredo")

    assert "Falha ao enviar" in caplog.text
    assert "segredo" not in caplog.text


def test_sem_chave_usa_smtp(monkeypatch):
    enviados = []
    monkeypatch.setattr(settings, "brevo_api_key", None)
    monkeypatch.setattr(envio_email, "_enviar_smtp", lambda *a: enviados.append(a))
    monkeypatch.setattr(envio_email.httpx, "post", lambda *a, **k: pytest.fail("não deveria usar o Brevo"))
    envio_email.enviar("a@exemplo.com", "Assunto", "texto")
    assert len(enviados) == 1


@pytest.mark.parametrize(
    "url, esperado",
    [
        ("postgresql://u:s@host:5432/db", "postgresql+psycopg://u:s@host:5432/db"),
        ("postgres://u:s@host:5432/db", "postgresql+psycopg://u:s@host:5432/db"),
        ("postgresql+psycopg://u:s@host/db", "postgresql+psycopg://u:s@host/db"),
        ("sqlite://", "sqlite://"),
    ],
)
def test_endereco_do_banco_usa_psycopg(url, esperado):
    assert Settings(secret_key="x" * 32, database_url=url).database_url == esperado


class PedidoFalso:
    def __init__(self, cabecalhos: dict, ip: str = "10.0.0.1"):
        self.headers = Headers(cabecalhos)  # como no Starlette: sem diferenciar maiúsculas
        self.client = type("Cliente", (), {"host": ip})()


def test_ip_do_cliente_sem_proxy_ignora_cabecalho(monkeypatch):
    monkeypatch.setattr(settings, "cabecalho_ip_real", None)
    # Sem proxy configurado, o cabeçalho poderia ser inventado por quem faz o pedido
    assert rotas_auth.ip_do_cliente(PedidoFalso({"x-real-ip": "1.2.3.4"})) == "10.0.0.1"


def test_ip_do_cliente_atras_do_proxy(monkeypatch):
    monkeypatch.setattr(settings, "cabecalho_ip_real", "X-Real-IP")
    assert rotas_auth.ip_do_cliente(PedidoFalso({"x-real-ip": " 1.2.3.4 "})) == "1.2.3.4"
    assert rotas_auth.ip_do_cliente(PedidoFalso({})) == "10.0.0.1"  # sem o cabeçalho, usa a conexão
