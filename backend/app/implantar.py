"""Prepara o banco a cada implantação: aplica as migrações e carrega o questionário.

Uso: python -m app.implantar. No Railway, roda a cada início da API, antes do servidor (railway.toml).
As duas etapas podem rodar quantas vezes for preciso: o Alembic só aplica o que falta, e a
carga não duplica nem altera perguntas existentes (só sincroniza o termo e a obrigatoriedade).

Troca de versão do questionário: se o banco tiver outra versão, a carga para (VersaoDiferente) e
a API não sobe. Para trocar dentro do próprio Railway, sem acesso externo ao banco, defina na API
RECARREGAR_QUESTIONARIO com a versão do código (ex.: "v3"): a troca apaga participações e
respostas, mantém as contas e carrega a versão nova. Depois, apague a variável.
"""

from pathlib import Path

from alembic import command
from alembic.config import Config

from app import questionario_v3
from app.config import settings
from app.database import SessionLocal
from app.seed import apagar_questionario, carregar, divergencias

PASTA_BACKEND = Path(__file__).resolve().parent.parent


def preparar_questionario(sessao) -> None:
    pedido = (settings.recarregar_questionario or "").strip()
    if pedido and pedido != questionario_v3.VERSAO:
        print(f"RECARREGAR_QUESTIONARIO={pedido!r} não é a versão do código ({questionario_v3.VERSAO}): ignorado.")
    elif pedido and divergencias(sessao, questionario_v3.PERGUNTAS):
        apagadas = apagar_questionario(sessao)
        n_modulos, n_perguntas = carregar(sessao)  # commit único: apagar + carregar
        print(
            f"Questionário trocado para {questionario_v3.VERSAO}: {apagadas} participação(ões) apagada(s), "
            f"{n_modulos} módulo(s) e {n_perguntas} pergunta(s) carregados. "
            "Já pode apagar a variável RECARREGAR_QUESTIONARIO."
        )
        return
    elif pedido:
        print(f"RECARREGAR_QUESTIONARIO={pedido}: o banco já está nessa versão, nada foi apagado.")

    n_modulos, n_perguntas = carregar(sessao)
    print(f"Carga concluída: {n_modulos} módulo(s) e {n_perguntas} pergunta(s) novos.")


def main() -> None:
    command.upgrade(Config(str(PASTA_BACKEND / "alembic.ini")), "head")
    print("Migrações aplicadas.")
    with SessionLocal() as sessao:
        preparar_questionario(sessao)


if __name__ == "__main__":
    main()
