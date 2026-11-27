"""Ponto de entrada do Alembic: liga as migrações ao banco do .env e aos modelos de app/models.py."""

from alembic import context
from sqlalchemy import create_engine

import app.models  # noqa: F401  (registra as tabelas em Base.metadata)
from app.config import settings
from app.database import Base

# Usado pelo --autogenerate para comparar o banco com models.py
target_metadata = Base.metadata


def _url() -> str:
    # Permite apontar para outro banco (ex.: nos testes) sem mexer no .env
    return context.config.attributes.get("url") or settings.database_url


def run_migrations_offline() -> None:
    """Gera o SQL sem conectar (alembic upgrade head --sql), útil para revisar ou anexar ao TCC."""
    context.configure(url=_url(), target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    engine = create_engine(_url())
    with engine.connect() as conexao:
        context.configure(
            connection=conexao,
            target_metadata=target_metadata,
            render_as_batch=conexao.dialect.name == "sqlite",  # SQLite não tem ALTER TABLE completo
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
