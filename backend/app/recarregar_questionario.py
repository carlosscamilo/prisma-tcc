"""Troca a versão do questionário no banco: apaga o antigo e carrega o de app/questionario_v3.py.

APAGA TAMBÉM AS PARTICIPAÇÕES E RESPOSTAS, porque elas apontam para as perguntas antigas, e libera
as contas para responder de novo (usuarios.respondeu = False). As contas ficam. Use só antes de a
coleta começar, quando as participações são de teste.

Uso (na pasta backend):
    .\\.venv\\Scripts\\python -m app.recarregar_questionario             # só mostra o que faria
    .\\.venv\\Scripts\\python -m app.recarregar_questionario --confirmar  # apaga e recarrega

Para o banco do Railway, defina antes DATABASE_URL com a "DATABASE_PUBLIC_URL" do serviço Postgres.
Tudo roda numa transação: se a carga falhar, nada é apagado.
"""

import sys

from sqlalchemy import func, select
from sqlalchemy.engine import make_url

from app.config import settings
from app.database import SessionLocal
from app.models import Participacao, Pergunta, Usuario
from app.seed import apagar_questionario, carregar, divergencias
from app import questionario_v3


def main(confirmar: bool) -> None:
    url = make_url(settings.database_url)
    print(f"Banco: {url.host or 'local'}:{url.port or ''}/{url.database}")

    with SessionLocal() as db:
        perguntas = db.scalar(select(func.count()).select_from(Pergunta))
        participacoes = db.scalars(select(Participacao)).all()
        concluidas = sum(p.status == "concluida" for p in participacoes)
        contas = db.scalar(select(func.count()).select_from(Usuario))
        diferentes = divergencias(db, questionario_v3.PERGUNTAS)

        print(f"Perguntas no banco: {perguntas}; no arquivo (v3): {len(questionario_v3.PERGUNTAS)}")
        print(f"Diferenças: {len(diferentes)}" + (f" (ex.: {'; '.join(diferentes[:3])})" if diferentes else ""))
        print(f"Participações que serão apagadas: {len(participacoes)} ({concluidas} concluída(s))")
        print(f"Contas mantidas: {contas}")

        if not confirmar:
            print("\nNada foi alterado. Para apagar e recarregar, rode de novo com --confirmar.")
            return

        apagar_questionario(db)
        n_modulos, n_perguntas = carregar(db)  # faz o commit: apagar + carregar numa transação só
        print(f"\nPronto: {n_modulos} módulo(s) e {n_perguntas} pergunta(s) carregados.")


if __name__ == "__main__":
    main(confirmar="--confirmar" in sys.argv[1:])
