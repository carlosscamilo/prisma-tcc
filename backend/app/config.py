from typing import Literal

from pydantic import field_validator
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

    # Atrás de um proxy (ex.: Railway), todas as requisições chegam com o IP do proxy. Este é o
    # cabeçalho em que o proxy põe o IP real de quem acessou (no Railway: X-Real-IP). Só defina
    # se houver um proxy na frente: sem ele, qualquer um poderia mandar o cabeçalho e burlar o
    # limite de pedidos por IP.
    cabecalho_ip_real: str | None = None

    # Troca de versão do questionário no deploy (app/implantar.py). Só age se for igual à versão
    # do código (ex.: "v3") e o banco tiver outra versão; aí APAGA participações e respostas e
    # carrega a nova. Apague a variável depois: esquecida, não faz nada (a versão já bate).
    recarregar_questionario: str | None = None

    # Fim da coleta: com COLETA_ENCERRADA=true, a API recusa cadastros e qualquer gravação de
    # respostas (iniciar, salvar, concluir), e o site mostra o aviso de coleta encerrada.
    # Login, recuperação de senha e leitura continuam funcionando.
    coleta_encerrada: bool = False

    # E-mail. Com BREVO_API_KEY, a API envia pela API HTTP do Brevo (produção). Sem ela, usa
    # SMTP; os padrões apontam para o Mailpit do docker-compose (desenvolvimento): nada sai da
    # máquina e os e-mails aparecem em http://localhost:8025.
    brevo_api_key: str | None = None
    smtp_host: str = "localhost"
    smtp_port: int = 1025
    smtp_usuario: str | None = None
    smtp_senha: str | None = None
    smtp_seguranca: Literal["nenhuma", "starttls", "ssl"] = "nenhuma"  # produção: starttls (587) ou ssl (465)
    email_remetente: str = "Pesquisa Prisma <nao-responda@prisma.local>"

    @field_validator("database_url")
    @classmethod
    def _usar_psycopg(cls, url: str) -> str:
        """Railway e outros serviços entregam "postgresql://" ou "postgres://", que o SQLAlchemy
        liga ao driver psycopg2 (não instalado). Troca pelo psycopg 3, o do requirements.txt."""
        for prefixo in ("postgresql://", "postgres://"):
            if url.startswith(prefixo):
                return "postgresql+psycopg://" + url.removeprefix(prefixo)
        return url


settings = Settings()
