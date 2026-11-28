"""Prepara o banco a cada implantação: aplica as migrações e carrega o questionário.

Uso: python -m app.implantar. No Railway, roda a cada início da API, antes do servidor (railway.toml).
As duas etapas podem rodar quantas vezes for preciso: o Alembic só aplica o que falta, e a
carga não duplica nem altera perguntas existentes (só sincroniza o termo e a obrigatoriedade).
"""

from pathlib import Path

from alembic import command
from alembic.config import Config

from app.database import SessionLocal
from app.seed import carregar

PASTA_BACKEND = Path(__file__).resolve().parent.parent


def main() -> None:
    command.upgrade(Config(str(PASTA_BACKEND / "alembic.ini")), "head")
    print("Migrações aplicadas.")
    with SessionLocal() as sessao:
        n_modulos, n_perguntas = carregar(sessao)
    print(f"Carga concluída: {n_modulos} módulo(s) e {n_perguntas} pergunta(s) novos.")


if __name__ == "__main__":
    main()
