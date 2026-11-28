"""Envio de e-mail.

Produção: API HTTP do Brevo, quando BREVO_API_KEY está definida. Hospedagens como o Railway
bloqueiam conexões SMTP de saída nos planos mais baratos; a API HTTP usa a porta 443 e passa.
Desenvolvimento: SMTP para o Mailpit (docker-compose), com os e-mails em http://localhost:8025.
Também dá para usar outro servidor SMTP em produção, preenchendo as variáveis SMTP_* no .env.
"""

import logging
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import parseaddr
from html import escape

import httpx

from app.config import settings

log = logging.getLogger(__name__)

URL_BREVO = "https://api.brevo.com/v3/smtp/email"

# Erros de envio que vão para o log (sem o conteúdo da mensagem) em vez de derrubar a tarefa
ERROS_DE_ENVIO = (OSError, smtplib.SMTPException, httpx.HTTPError)


def enviar(para: str, assunto: str, texto: str, html: str | None = None) -> None:
    if settings.brevo_api_key:
        _enviar_brevo(para, assunto, texto, html)
    else:
        _enviar_smtp(para, assunto, texto, html)


def _enviar_brevo(para: str, assunto: str, texto: str, html: str | None) -> None:
    nome, endereco = parseaddr(settings.email_remetente)
    corpo = {
        "sender": {"name": nome, "email": endereco} if nome else {"email": endereco},
        "to": [{"email": para}],
        "subject": assunto,
        "textContent": texto,
    }
    if html:
        corpo["htmlContent"] = html
    resposta = httpx.post(
        URL_BREVO,
        json=corpo,
        headers={"api-key": settings.brevo_api_key, "accept": "application/json"},
        timeout=10,
    )
    resposta.raise_for_status()  # erro do Brevo (chave errada, remetente não validado...) vira HTTPError


def _enviar_smtp(para: str, assunto: str, texto: str, html: str | None) -> None:
    mensagem = EmailMessage()
    mensagem["From"] = settings.email_remetente
    mensagem["To"] = para
    mensagem["Subject"] = assunto
    mensagem.set_content(texto)
    if html:
        mensagem.add_alternative(html, subtype="html")

    contexto = ssl.create_default_context()
    if settings.smtp_seguranca == "ssl":
        servidor = smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port, timeout=10, context=contexto)
    else:
        servidor = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10)
    with servidor:
        if settings.smtp_seguranca == "starttls":
            servidor.starttls(context=contexto)
        if settings.smtp_usuario:
            servidor.login(settings.smtp_usuario, settings.smtp_senha or "")
        servidor.send_message(mensagem)


def enviar_link_redefinicao(para: str, nome: str, link: str) -> None:
    """Roda em segundo plano (BackgroundTasks). Falhas vão para o log SEM o link, que dá acesso à conta."""
    minutos = settings.reset_token_expire_minutes
    primeiro_nome = nome.split(" ")[0]
    texto = (
        f"Olá, {primeiro_nome}.\n\n"
        "Recebemos um pedido para redefinir a senha da sua conta na pesquisa.\n"
        f"Para criar uma nova senha, acesse o link abaixo (válido por {minutos} minutos e uma única vez):\n\n"
        f"{link}\n\n"
        "Se não foi você, ignore este e-mail: sua senha continua a mesma."
    )
    html = (
        f"<p>Olá, {escape(primeiro_nome)}.</p>"
        "<p>Recebemos um pedido para redefinir a senha da sua conta na pesquisa.</p>"
        f'<p><a href="{escape(link)}">Criar uma nova senha</a></p>'
        f"<p>O link vale por {minutos} minutos e pode ser usado uma única vez.</p>"
        "<p>Se não foi você, ignore este e-mail: sua senha continua a mesma.</p>"
    )
    try:
        enviar(para, "Redefinição de senha", texto, html)
    except ERROS_DE_ENVIO as erro:
        log.error("Falha ao enviar e-mail de redefinição de senha: %s", type(erro).__name__)
