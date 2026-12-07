import random
from collections import defaultdict
from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.deps import DbSession, UsuarioAtual, exigir_coleta_aberta
from app.models import Escala, Modulo, Participacao, Pergunta, Resposta, Usuario
from app.respostas import Escolhas, RespostaInvalida, condicao_atendida, montar_linhas
from app.schemas import EnvioRespostas, ItemMatriz, Questionario, RespostaEnvio, StatusParticipacao

router = APIRouter(prefix="/questionario", tags=["Questionário"])

JA_ENCERRADO = "Sua participação já foi encerrada."


def _status_do_usuario(db: Session, usuario: Usuario) -> StatusParticipacao:
    participacao = _buscar_participacao(db, usuario.id)
    if participacao is not None:
        return _status(participacao)
    # Participação encerrada já foi desvinculada: só se sabe que a pessoa participou
    return StatusParticipacao(status="encerrada" if usuario.respondeu else "nao_iniciada")


def _encerrar(db: Session, participacao: Participacao, usuario: Usuario, status: str) -> StatusParticipacao:
    """Encerra e DESVINCULA a participação do usuário (anonimato), tudo na mesma transação."""
    agora = datetime.now(UTC)
    participacao.status = status
    participacao.concluida_em = agora
    participacao.tempo_resposta_segundos = _segundos(participacao, agora)
    resultado = _status(participacao)  # devolvido uma única vez, antes de perder o vínculo

    db.get(Usuario, usuario.id, with_for_update=True).respondeu = True
    participacao.usuario_id = None
    db.commit()
    return resultado


def _em_utc(momento: datetime | None) -> datetime | None:
    # SQLite devolve datas sem fuso; tudo é gravado em UTC
    if momento is None:
        return None
    return momento if momento.tzinfo else momento.replace(tzinfo=UTC)


def _status(participacao: Participacao | None) -> StatusParticipacao:
    if participacao is None:
        return StatusParticipacao(status="nao_iniciada")
    return StatusParticipacao(
        status=participacao.status,
        iniciada_em=_em_utc(participacao.iniciada_em),
        concluida_em=_em_utc(participacao.concluida_em),
        tempo_resposta_segundos=participacao.tempo_resposta_segundos,
        ordem_aleatoria=participacao.ordem_aleatoria,
    )


def _buscar_participacao(db: Session, usuario_id: int, travar: bool = False) -> Participacao | None:
    consulta = select(Participacao).where(Participacao.usuario_id == usuario_id)
    if travar:
        consulta = consulta.with_for_update()  # evita dois envios simultâneos (PostgreSQL)
    return db.scalar(consulta)


def _participacao_aberta(db: Session, usuario: Usuario) -> Participacao:
    participacao = _buscar_participacao(db, usuario.id, travar=True)
    if participacao is None:
        if usuario.respondeu:
            raise HTTPException(status.HTTP_409_CONFLICT, detail=JA_ENCERRADO)
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Inicie o questionário antes de responder.")
    return participacao  # com vínculo = ainda em andamento


def _perguntas_ativas(db: Session) -> list[Pergunta]:
    return list(
        db.scalars(
            select(Pergunta)
            .where(Pergunta.ativa.is_(True))
            .options(
                selectinload(Pergunta.opcoes_proprias),
                selectinload(Pergunta.subitens),
                selectinload(Pergunta.escala).selectinload(Escala.opcoes),
                selectinload(Pergunta.opcoes_de).selectinload(Pergunta.opcoes_proprias),
            )
            .order_by(Pergunta.ordem)
        )
    )


def _respostas_gravadas(db: Session, participacao: Participacao) -> list[Resposta]:
    return list(
        db.scalars(
            select(Resposta)
            .where(Resposta.participacao_id == participacao.id)
            .options(selectinload(Resposta.opcao), selectinload(Resposta.pergunta))
        )
    )


def _escolhas(respostas: list[Resposta]) -> Escolhas:
    escolhas: Escolhas = defaultdict(list)
    for r in respostas:
        if r.opcao is not None and r.subitem_id is None:
            escolhas[r.pergunta.codigo].append(r.opcao)
    return escolhas


@router.get("", response_model=Questionario)
def obter_questionario(db: DbSession, _: UsuarioAtual) -> Questionario:
    """Estrutura completa: módulos, escalas compartilhadas e perguntas ativas, em ordem."""
    return Questionario.model_validate(
        {
            "modulos": db.scalars(select(Modulo).order_by(Modulo.ordem)).all(),
            "escalas": db.scalars(select(Escala).options(selectinload(Escala.opcoes))).all(),
            "perguntas": _perguntas_ativas(db),
        },
        from_attributes=True,
    )


@router.get("/participacao", response_model=StatusParticipacao)
def status_participacao(db: DbSession, usuario: UsuarioAtual) -> StatusParticipacao:
    """Situação do usuário: nao_iniciada, em_andamento ou encerrada."""
    return _status_do_usuario(db, usuario)


@router.post("/iniciar", response_model=StatusParticipacao)
def iniciar(db: DbSession, usuario: UsuarioAtual) -> StatusParticipacao:
    """Marca o início e sorteia a ordem dos grupos aleatórios. Chamar de novo não reinicia nada."""
    exigir_coleta_aberta()
    # Trava a linha do usuário: evita iniciar de novo no mesmo instante em que outra
    # requisição encerra (e desvincula) a participação
    usuario = db.get(Usuario, usuario.id, with_for_update=True, populate_existing=True)
    if usuario.respondeu:
        raise HTTPException(status.HTTP_409_CONFLICT, detail=JA_ENCERRADO)
    participacao = _buscar_participacao(db, usuario.id)

    if participacao is None:
        grupos: dict[str, list[str]] = defaultdict(list)
        for p in _perguntas_ativas(db):
            if p.grupo_aleatorio:
                grupos[p.grupo_aleatorio].append(p.codigo)
        for codigos in grupos.values():
            random.shuffle(codigos)

        participacao = Participacao(
            usuario_id=usuario.id, iniciada_em=datetime.now(UTC), ordem_aleatoria=dict(grupos)
        )
        db.add(participacao)
        try:
            db.commit()
        except IntegrityError:  # duas chamadas ao mesmo tempo: fica a que chegou primeiro
            db.rollback()
            participacao = _buscar_participacao(db, usuario.id)

    return _status(participacao)


@router.get("/respostas", response_model=list[RespostaEnvio])
def respostas_salvas(db: DbSession, usuario: UsuarioAtual) -> list[RespostaEnvio]:
    """Respostas já salvas, no mesmo formato do envio (para retomar de onde parou).

    Depois de encerrada, a participação não pertence mais a ninguém: devolve lista vazia."""
    participacao = _buscar_participacao(db, usuario.id)
    if participacao is None:
        return []

    por_pergunta: dict[int, RespostaEnvio] = {}
    for r in sorted(_respostas_gravadas(db, participacao), key=lambda r: (r.pergunta.ordem, r.id)):
        envio = por_pergunta.setdefault(r.pergunta_id, RespostaEnvio(pergunta_id=r.pergunta_id))
        tipo = r.pergunta.tipo
        if tipo == "unica":
            envio.opcao_id = r.opcao_id
        elif tipo == "multipla":
            envio.opcoes = (envio.opcoes or []) + [r.opcao_id]
        elif tipo == "matriz":
            envio.itens = (envio.itens or []) + [ItemMatriz(subitem_id=r.subitem_id, opcao_id=r.opcao_id)]
        if r.texto is not None:
            envio.texto = r.texto
    return list(por_pergunta.values())


@router.put("/respostas", response_model=StatusParticipacao)
def salvar_respostas(dados: EnvioRespostas, db: DbSession, usuario: UsuarioAtual) -> StatusParticipacao:
    """Salva as respostas de algumas perguntas (ex.: de um bloco), substituindo as anteriores delas.

    Se alguma opção escolhida encerra a participação (TCLE recusado, filtro "Não"),
    o status passa a `inelegivel`.
    """
    exigir_coleta_aberta()
    participacao = _participacao_aberta(db, usuario)
    perguntas = {p.id: p for p in _perguntas_ativas(db)}

    enviadas = [r.pergunta_id for r in dados.respostas]
    if len(enviadas) != len(set(enviadas)):
        raise HTTPException(422, detail="Cada pergunta deve aparecer uma única vez no envio.")
    if set(enviadas) - set(perguntas):
        raise HTTPException(422, detail="Há respostas para perguntas inexistentes ou desativadas.")

    escolhas = _escolhas(_respostas_gravadas(db, participacao))
    novas: list[Resposta] = []
    # Na ordem do questionário, para que o 1.2 enviado junto já valha para o 1.3 e o 2.7
    for envio in sorted(dados.respostas, key=lambda r: perguntas[r.pergunta_id].ordem):
        pergunta = perguntas[envio.pergunta_id]
        if not condicao_atendida(pergunta, escolhas):
            raise HTTPException(422, detail=f"A pergunta {pergunta.codigo} não se aplica às suas respostas.")
        try:
            linhas = montar_linhas(pergunta, envio, escolhas)
        except RespostaInvalida as erro:
            raise HTTPException(422, detail=str(erro)) from None
        if pergunta.tipo in ("unica", "multipla"):
            opcoes = {o.id: o for o in pergunta.opcoes}
            escolhas[pergunta.codigo] = [opcoes[linha.opcao_id] for linha in linhas]
        novas.extend(linhas)

    db.execute(
        delete(Resposta).where(
            Resposta.participacao_id == participacao.id, Resposta.pergunta_id.in_(enviadas)
        )
    )
    for linha in novas:
        linha.participacao_id = participacao.id
    db.add_all(novas)

    if any(o.encerra for opcoes in escolhas.values() for o in opcoes):
        return _encerrar(db, participacao, usuario, "inelegivel")
    db.commit()
    return _status(participacao)


@router.post("/concluir", response_model=StatusParticipacao)
def concluir(db: DbSession, usuario: UsuarioAtual) -> StatusParticipacao:
    """Confere as obrigatórias que se aplicam, registra a checagem de atenção, encerra e desvincula."""
    exigir_coleta_aberta()
    participacao = _participacao_aberta(db, usuario)
    gravadas = _respostas_gravadas(db, participacao)
    escolhas = _escolhas(gravadas)
    respondidas = {r.pergunta_id for r in gravadas}

    faltando, nao_se_aplicam, atencao_ok = [], [], True
    for pergunta in _perguntas_ativas(db):
        if not condicao_atendida(pergunta, escolhas):
            nao_se_aplicam.append(pergunta.id)  # ex.: mudou o 1.2 depois de responder o 2.7
        elif pergunta.obrigatoria and pergunta.id not in respondidas:
            faltando.append(pergunta.codigo)
        elif pergunta.opcoes_de is not None and not {o.id for o in escolhas[pergunta.codigo]} <= {
            o.id for o in escolhas[pergunta.opcoes_de.codigo]
        }:
            faltando.append(pergunta.codigo)  # ex.: desmarcou no 1.2 a ferramenta escolhida no 1.3
        if pergunta.valor_esperado is not None:
            valores = [r.valor for r in gravadas if r.pergunta_id == pergunta.id]
            atencao_ok = atencao_ok and valores == [pergunta.valor_esperado]

    if faltando:
        raise HTTPException(422, detail=f"Faltam respostas: {', '.join(faltando)}.")

    if nao_se_aplicam:
        db.execute(
            delete(Resposta).where(
                Resposta.participacao_id == participacao.id, Resposta.pergunta_id.in_(nao_se_aplicam)
            )
        )
    participacao.atencao_ok = atencao_ok
    return _encerrar(db, participacao, usuario, "concluida")


def _segundos(participacao: Participacao, fim: datetime) -> int:
    return max(int((fim - _em_utc(participacao.iniciada_em)).total_seconds()), 0)
