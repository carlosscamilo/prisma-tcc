from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    secret_key: str
    database_url: str  # ex.: postgresql+psycopg://usuario:senha@localhost:5432/prisma
    access_token_expire_minutes: int = 60
    remember_token_expire_days: int = 7  # validade quando o usuário marca "Lembrar-me"
    cors_origins: list[str] = ["http://localhost:5173"]

    # Endereço do frontend, usado para montar o link enviado por e-mail
    frontend_url: str = "http://localhost:5173"
    reset_token_expire_minutes: int = 30

    # E-mail (SMTP). Os padrões apontam para o Mailpit do docker-compose (desenvolvimento):
    # nada sai da máquina e os e-mails aparecem em http://localhost:8025.
    # Em produção, defina estes valores no .env com os dados do servidor SMTP.
    smtp_host: str = "localhost"
    smtp_port: int = 1025
    smtp_usuario: str | None = None
    smtp_senha: str | None = None
    smtp_seguranca: Literal["nenhuma", "starttls", "ssl"] = "nenhuma"  # produção: starttls (587) ou ssl (465)
    email_remetente: str = "Pesquisa Prisma <nao-responda@prisma.local>"


settings = Settings()
