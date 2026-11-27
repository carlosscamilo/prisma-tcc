r"""Garante que as migrações (pasta migrations/) criam exatamente as tabelas de app/models.py.

Se este teste falhar depois de mudar models.py, falta gerar uma migração:
    .\.venv\Scripts\alembic revision --autogenerate -m "descricao"
"""

from pathlib import Path

from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
from sqlalchemy import create_engine

from app.database import Base

RAIZ = Path(__file__).resolve().parent.parent


def _config(url: str) -> Config:
    config = Config(str(RAIZ / "alembic.ini"))
    config.attributes["url"] = url
    return config


def test_migracoes_batem_com_os_modelos(tmp_path):
    url = f"sqlite:///{tmp_path / 'migracoes.db'}"
    command.upgrade(_config(url), "head")

    engine = create_engine(url)
    with engine.connect() as conexao:
        diferencas = compare_metadata(MigrationContext.configure(conexao), Base.metadata)
    engine.dispose()
    assert diferencas == []


def test_downgrade_volta_ao_banco_vazio(tmp_path):
    url = f"sqlite:///{tmp_path / 'migracoes.db'}"
    command.upgrade(_config(url), "head")
    command.downgrade(_config(url), "base")
