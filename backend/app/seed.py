r"""Carga da estrutura do questionário (módulos, escalas, perguntas, opções e subitens).

Uso (na pasta backend, depois de `.\.venv\Scripts\alembic upgrade head`):
    .\.venv\Scripts\python -m app.seed

As perguntas ficam em `app/questionario_v3.py`. A carga é idempotente: só cria o que ainda não
existe (módulos pela `ordem`, escalas e perguntas pelo `codigo`). O que já existe NÃO é alterado,
porque mudar uma pergunta depois de respondida contamina a análise. Para retirar uma pergunta,
marque `ativa=False` no banco em vez de apagar.

Se o banco tiver outra versão do questionário (um código que não existe mais, ou com outro
enunciado), a carga para com `VersaoDiferente` em vez de misturar as duas. Trocar de versão é com
`app/recarregar_questionario.py`, que apaga o questionário antigo (e as participações) e carrega o novo.

Exceções, sempre atualizadas porque não mudam o conteúdo das perguntas:
- o texto do termo de consentimento (instrução da pergunta 0.1), que não é variável de análise e
  precisa refletir a versão vigente do TCLE;
- a obrigatoriedade (`obrigatoria`), que só muda o que o sistema exige antes de finalizar.
"""

from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session

from app import questionario_v3
from app.database import SessionLocal
from app.models import Escala, Modulo, Opcao, Participacao, Pergunta, Resposta, Subitem, Usuario

TIPOS = {"unica", "multipla", "matriz", "aberta"}


class VersaoDiferente(RuntimeError):
    """O banco tem outra versão do questionário: a carga normal misturaria as duas."""


def divergencias(db: Session, perguntas: list[dict]) -> list[str]:
    """Perguntas do banco que não batem com o arquivo: código que saiu ou enunciado diferente.
    Perguntas novas no arquivo não contam: a carga normal só as acrescenta."""
    do_arquivo = {p["codigo"]: p["enunciado"] for p in perguntas}
    diferentes = []
    for pergunta in db.scalars(select(Pergunta).order_by(Pergunta.ordem)):
        if pergunta.codigo not in do_arquivo:
            diferentes.append(f"{pergunta.codigo} não existe mais")
        elif pergunta.enunciado != do_arquivo[pergunta.codigo]:
            diferentes.append(f"{pergunta.codigo} mudou de enunciado")
    return diferentes


def apagar_questionario(db: Session) -> int:
    """Apaga participações, respostas e toda a estrutura do questionário, e libera as contas para
    responder de novo. As contas (usuarios) ficam. Devolve quantas participações foram apagadas."""
    participacoes = db.query(Participacao).count()
    db.execute(delete(Resposta))
    db.execute(delete(Participacao))
    db.execute(update(Usuario).values(respondeu=False))
    db.execute(delete(Subitem))
    db.execute(update(Pergunta).values(opcoes_de_id=None))
    db.execute(delete(Opcao))
    db.execute(delete(Pergunta))
    db.execute(delete(Escala))
    db.execute(delete(Modulo))
    db.flush()
    return participacoes


def _opcoes(itens: list) -> list[Opcao]:
    """Converte a lista de opções (strings ou dicts) em objetos, numerando `valor` 1, 2, 3..."""
    opcoes = []
    proximo_valor = 1
    for ordem, item in enumerate(itens, start=1):
        dados = {"rotulo": item} if isinstance(item, str) else dict(item)
        if "valor" not in dados:
            dados["valor"] = proximo_valor
            proximo_valor += 1
        opcoes.append(Opcao(ordem=ordem, **dados))
    return opcoes


def validar(perguntas: list[dict], escalas: dict, modulos: list) -> None:
    codigos = [p["codigo"] for p in perguntas]
    if len(codigos) != len(set(codigos)):
        raise ValueError("Há perguntas com código repetido.")
    ordens_modulos = {m[0] for m in modulos}

    for p in perguntas:
        c = p["codigo"]
        if p["tipo"] not in TIPOS:
            raise ValueError(f"Pergunta {c}: tipo inválido '{p['tipo']}'.")
        if p["modulo"] not in ordens_modulos:
            raise ValueError(f"Pergunta {c}: módulo {p['modulo']} não existe.")
        fontes = [k for k in ("escala", "opcoes", "opcoes_de") if k in p]
        if p["tipo"] == "aberta":
            if fontes:
                raise ValueError(f"Pergunta {c}: pergunta aberta não tem opções.")
        elif len(fontes) != 1:
            raise ValueError(f"Pergunta {c}: informe exatamente um de escala, opcoes ou opcoes_de.")
        if "escala" in p and p["escala"] not in escalas:
            raise ValueError(f"Pergunta {c}: escala '{p['escala']}' não existe.")
        if "opcoes_de" in p and codigos.index(p["opcoes_de"]) > codigos.index(c):
            raise ValueError(f"Pergunta {c}: opcoes_de deve apontar para uma pergunta anterior.")
        if (p["tipo"] == "matriz") != bool(p.get("subitens")):
            raise ValueError(f"Pergunta {c}: só perguntas em matriz têm subitens (e toda matriz tem).")
        if "condicao" in p and codigos.index(p["condicao"]["pergunta"]) > codigos.index(c):
            raise ValueError(f"Pergunta {c}: a condição deve depender de uma pergunta anterior.")


def carregar(
    db: Session,
    modulos=questionario_v3.MODULOS,
    escalas=questionario_v3.ESCALAS,
    perguntas=questionario_v3.PERGUNTAS,
) -> tuple[int, int]:
    validar(perguntas, escalas, modulos)
    diferentes = divergencias(db, perguntas)
    if diferentes:
        raise VersaoDiferente(
            "O banco tem outra versão do questionário (" + "; ".join(diferentes[:5])
            + (" ..." if len(diferentes) > 5 else "")
            + "). Para trocar de versão, rode: python -m app.recarregar_questionario"
        )

    modulos_db = {m.ordem: m for m in db.scalars(select(Modulo))}
    novos_modulos = 0
    for ordem, titulo, descricao in modulos:
        if ordem not in modulos_db:
            modulos_db[ordem] = Modulo(ordem=ordem, titulo=titulo, descricao=descricao)
            db.add(modulos_db[ordem])
            novos_modulos += 1

    escalas_db = {e.codigo: e for e in db.scalars(select(Escala))}
    for codigo, itens in escalas.items():
        if codigo not in escalas_db:
            escalas_db[codigo] = Escala(codigo=codigo, opcoes=_opcoes(itens))
            db.add(escalas_db[codigo])
    db.flush()

    perguntas_db = {p.codigo: p for p in db.scalars(select(Pergunta))}
    novas_perguntas = 0
    for posicao, p in enumerate(perguntas, start=1):
        if p["codigo"] in perguntas_db:
            continue
        pergunta = Pergunta(
            codigo=p["codigo"],
            ordem=posicao * 10,  # deixa espaço para inserir perguntas entre as existentes
            modulo_id=modulos_db[p["modulo"]].id,
            tipo=p["tipo"],
            enunciado=p["enunciado"],
            instrucao=p.get("instrucao"),
            escala=escalas_db[p["escala"]] if "escala" in p else None,
            opcoes_de=perguntas_db[p["opcoes_de"]] if "opcoes_de" in p else None,
            condicao=p.get("condicao"),
            grupo_aleatorio=p.get("grupo_aleatorio"),
            valor_esperado=p.get("valor_esperado"),
            obrigatoria=p.get("obrigatoria", True),
            ativa=p.get("ativa", True),
            opcoes_proprias=_opcoes(p.get("opcoes", [])),
            subitens=[
                Subitem(ordem=i, codigo=codigo, texto=texto)
                for i, (codigo, texto) in enumerate(p.get("subitens", []), start=1)
            ],
        )
        db.add(pergunta)
        db.flush()
        perguntas_db[p["codigo"]] = pergunta
        novas_perguntas += 1

    _atualizar_termo(perguntas, perguntas_db)
    _atualizar_obrigatoriedade(perguntas, perguntas_db)
    db.commit()
    return novos_modulos, novas_perguntas


def _atualizar_termo(perguntas: list[dict], perguntas_db: dict[str, Pergunta]) -> None:
    termo = next((p for p in perguntas if p["codigo"] == questionario_v3.CODIGO_TERMO), None)
    existente = perguntas_db.get(questionario_v3.CODIGO_TERMO)
    if termo is not None and existente is not None and existente.instrucao != termo.get("instrucao"):
        existente.instrucao = termo.get("instrucao")


def _atualizar_obrigatoriedade(perguntas: list[dict], perguntas_db: dict[str, Pergunta]) -> None:
    for p in perguntas:
        existente = perguntas_db.get(p["codigo"])
        obrigatoria = p.get("obrigatoria", True)
        if existente is not None and existente.obrigatoria != obrigatoria:
            existente.obrigatoria = obrigatoria


if __name__ == "__main__":
    # As tabelas precisam existir: rode antes `alembic upgrade head`
    with SessionLocal() as sessao:
        n_modulos, n_perguntas = carregar(sessao)
    print(f"Carga concluída: {n_modulos} módulo(s) e {n_perguntas} pergunta(s) novos.")
