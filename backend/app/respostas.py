"""Regras do questionário: valida o que foi enviado e transforma em linhas da tabela `respostas`."""

from app.models import Opcao, Pergunta, Resposta
from app.schemas import RespostaEnvio

TAMANHO_MAXIMO_TEXTO = 5000


class RespostaInvalida(ValueError):
    pass


# Opções escolhidas até agora, por código da pergunta (usado em condições e no opcoes_de)
Escolhas = dict[str, list[Opcao]]


def condicao_atendida(pergunta: Pergunta, escolhas: Escolhas) -> bool:
    if not pergunta.condicao:
        return True
    marcadas = {o.codigo for o in escolhas.get(pergunta.condicao["pergunta"], [])}
    return bool(marcadas & set(pergunta.condicao["alguma_opcao"]))


def _texto(valor: str | None) -> str | None:
    texto = (valor or "").strip()
    if len(texto) > TAMANHO_MAXIMO_TEXTO:
        raise RespostaInvalida(f"O texto passa de {TAMANHO_MAXIMO_TEXTO} caracteres.")
    return texto or None


def montar_linhas(pergunta: Pergunta, envio: RespostaEnvio, escolhas: Escolhas) -> list[Resposta]:
    """Valida a resposta de UMA pergunta e devolve as linhas a gravar (sem participacao_id)."""
    c = pergunta.codigo
    campos = {
        "opcao_id": envio.opcao_id is not None,
        "opcoes": envio.opcoes is not None,
        "itens": envio.itens is not None,
    }
    esperado = {"unica": "opcao_id", "multipla": "opcoes", "matriz": "itens", "aberta": None}[pergunta.tipo]
    if any(usado for campo, usado in campos.items() if campo != esperado):
        raise RespostaInvalida(f"Pergunta {c}: use só o campo '{esperado or 'texto'}'.")

    if pergunta.opcoes_de is not None:  # ex.: 1.3 só aceita o que foi marcado no 1.2
        validas = {o.id: o for o in escolhas.get(pergunta.opcoes_de.codigo, [])}
    else:
        validas = {o.id: o for o in pergunta.opcoes}

    def opcao(opcao_id: int) -> Opcao:
        if opcao_id not in validas:
            raise RespostaInvalida(f"Pergunta {c}: opção inválida.")
        return validas[opcao_id]

    texto = _texto(envio.texto)

    if pergunta.tipo == "aberta":
        if texto is None:
            if pergunta.obrigatoria:
                raise RespostaInvalida(f"Pergunta {c}: resposta obrigatória.")
            return []
        return [Resposta(pergunta_id=pergunta.id, texto=texto)]

    if pergunta.tipo == "matriz":
        por_subitem = {}
        for item in envio.itens:
            if item.subitem_id in por_subitem:
                raise RespostaInvalida(f"Pergunta {c}: subitem respondido duas vezes.")
            por_subitem[item.subitem_id] = opcao(item.opcao_id)
        if set(por_subitem) != {s.id for s in pergunta.subitens}:
            raise RespostaInvalida(f"Pergunta {c}: responda todas as linhas.")
        return [
            Resposta(pergunta_id=pergunta.id, subitem_id=s, opcao_id=o.id, valor=o.valor)
            for s, o in por_subitem.items()
        ]

    if pergunta.tipo == "unica":
        escolhidas = [opcao(envio.opcao_id)]
    else:  # multipla
        if not envio.opcoes or len(set(envio.opcoes)) != len(envio.opcoes):
            raise RespostaInvalida(f"Pergunta {c}: marque ao menos uma opção, sem repetir.")
        escolhidas = [opcao(i) for i in envio.opcoes]
        if len(escolhidas) > 1 and any(o.exclusiva for o in escolhidas):
            raise RespostaInvalida(f'Pergunta {c}: "{next(o.rotulo for o in escolhidas if o.exclusiva)}" '
                                   "não pode ser marcada com outras opções.")

    # "Outra: ____" pede texto; no opcoes_de o texto já foi dado na pergunta de origem
    pede_texto = pergunta.opcoes_de is None and any(o.permite_texto for o in escolhidas)
    if pede_texto and texto is None:
        raise RespostaInvalida(f"Pergunta {c}: descreva a opção \"Outra\".")
    return [
        Resposta(
            pergunta_id=pergunta.id,
            opcao_id=o.id,
            valor=o.valor,
            texto=texto if pede_texto and o.permite_texto else None,
        )
        for o in escolhidas
    ]
