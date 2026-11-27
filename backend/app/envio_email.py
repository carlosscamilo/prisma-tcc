"""Envio de e-mail por SMTP.

Desenvolvimento: Mailpit (docker-compose), e-mails visíveis em http://localhost:8025.
Produção: servidor SMTP definido no .env (SMTP_HOST, SMTP_PORT, SMTP_USUARIO, SMTP_SENHA,
SMTP_SEGURANCA, EMAIL_REMETENTE). Trocar de servidor é só mudar o .env.
"""

import logging
import smtplib
import ssl
from email.message import EmailMessage
from html import escape

from app.config import settings

log = logging.getLogger(__name__)


def enviar(para: str, assunto: str, texto: str, html: str | None = None) -> None:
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
    except (OSError, smtplib.SMTPException) as erro:
        log.error("Falha ao enviar e-mail de redefinição de senha: %s", type(erro).__name__)
