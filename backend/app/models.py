from datetime import date, datetime

from sqlalchemy import (
    JSON,
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    false,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

Json = JSON().with_variant(JSONB(), "postgresql")


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(150))
    cpf: Mapped[str] = mapped_column(String(11), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(254), unique=True, index=True)
    senha_hash: Mapped[str] = mapped_column(String(255))
    # Só a data, sem hora: com a hora exata do cadastro daria para achar a participação
    # que começou logo depois e desfazer o anonimato.
    criado_em: Mapped[date] = mapped_column(Date, server_default=func.current_date())
    # Marca que a pessoa já participou (concluiu ou foi encerrada no filtro/TCLE).
    # É só sim/não, de propósito: nenhuma data que permita cruzar com `participacoes`.
    respondeu: Mapped[bool] = mapped_column(Boolean, default=False, server_default=false())
    # Última redefinição de senha: logins emitidos antes disso deixam de valer
    senha_alterada_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    participacao: Mapped["Participacao | None"] = relationship(back_populates="usuario")


# ---------- Estrutura do questionário (carregada por app/seed.py) ----------


class Modulo(Base):
    """Bloco do questionário (0 a 7)."""

    __tablename__ = "modulos"

    id: Mapped[int] = mapped_column(primary_key=True)
    ordem: Mapped[int] = mapped_column(unique=True)
    titulo: Mapped[str] = mapped_column(String(150))
    descricao: Mapped[str] = mapped_column(Text)

    perguntas: Mapped[list["Pergunta"]] = relationship(
        back_populates="modulo", order_by="Pergunta.ordem"
    )


class Escala(Base):
    """Conjunto de opções reutilizado por várias perguntas (ex.: concordância de 5 pontos)."""

    __tablename__ = "escalas"

    id: Mapped[int] = mapped_column(primary_key=True)
    codigo: Mapped[str] = mapped_column(String(40), unique=True)

    opcoes: Mapped[list["Opcao"]] = relationship(order_by="Opcao.ordem")


class Pergunta(Base):
    """Depois que houver respostas, não edite: desative (ativa=False) e crie outra."""

    __tablename__ = "perguntas"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"))
    codigo: Mapped[str] = mapped_column(String(10), unique=True)  # "2.4", "6.A": o mesmo do documento
    ordem: Mapped[int] = mapped_column(unique=True)  # ordem global no questionário
    tipo: Mapped[str] = mapped_column(String(10))  # unica | multipla | matriz | aberta
    enunciado: Mapped[str] = mapped_column(Text)
    instrucao: Mapped[str | None] = mapped_column(Text)
    # Opções: de uma escala compartilhada, da própria pergunta, ou as marcadas em outra (opcoes_de)
    escala_id: Mapped[int | None] = mapped_column(ForeignKey("escalas.id"))
    opcoes_de_id: Mapped[int | None] = mapped_column(ForeignKey("perguntas.id"))
    # Ex.: {"pergunta": "1.2", "alguma_opcao": ["ide_agente", "agente_terminal"]}
    condicao: Mapped[dict | None] = mapped_column(Json)
    grupo_aleatorio: Mapped[str | None] = mapped_column(String(30))
    valor_esperado: Mapped[int | None]  # checagem de atenção: nunca enviar ao frontend
    obrigatoria: Mapped[bool] = mapped_column(Boolean, default=True)
    ativa: Mapped[bool] = mapped_column(Boolean, default=True)

    modulo: Mapped[Modulo] = relationship(back_populates="perguntas")
    escala: Mapped[Escala | None] = relationship()
    opcoes_de: Mapped["Pergunta | None"] = relationship(remote_side=[id])
    opcoes_proprias: Mapped[list["Opcao"]] = relationship(order_by="Opcao.ordem")
    subitens: Mapped[list["Subitem"]] = relationship(order_by="Subitem.ordem")

    @property
    def opcoes(self) -> list["Opcao"]:
        if self.opcoes_de is not None:
            return self.opcoes_de.opcoes
        return self.escala.opcoes if self.escala else self.opcoes_proprias


class Opcao(Base):
    """Opção de resposta. Pertence a uma escala OU a uma pergunta, nunca às duas."""

    __tablename__ = "opcoes"
    __table_args__ = (
        CheckConstraint("(escala_id IS NULL) <> (pergunta_id IS NULL)", name="opcao_tem_um_dono"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    escala_id: Mapped[int | None] = mapped_column(ForeignKey("escalas.id"))
    pergunta_id: Mapped[int | None] = mapped_column(ForeignKey("perguntas.id"))
    ordem: Mapped[int]
    codigo: Mapped[str | None] = mapped_column(String(40))
    rotulo: Mapped[str] = mapped_column(Text)
    rotulo_curto: Mapped[str | None] = mapped_column(String(80))
    valor: Mapped[int | None] = mapped_column(Integer)  # None = fora da escala ("Não sei")
    permite_texto: Mapped[bool] = mapped_column(Boolean, default=False)
    exclusiva: Mapped[bool] = mapped_column(Boolean, default=False)
    encerra: Mapped[bool] = mapped_column(Boolean, default=False)


class Subitem(Base):
    """Linha de uma pergunta em matriz (ex.: 2.4a). O código é o nome da variável na análise."""

    __tablename__ = "subitens"

    id: Mapped[int] = mapped_column(primary_key=True)
    pergunta_id: Mapped[int] = mapped_column(ForeignKey("perguntas.id"))
    ordem: Mapped[int]
    codigo: Mapped[str] = mapped_column(String(10), unique=True)
    texto: Mapped[str] = mapped_column(Text)


# ---------- Respostas ----------


class Participacao(Base):
    """Participação no questionário.

    Anonimato: `usuario_id` só fica preenchido enquanto a pessoa responde (para retomar e para
    impedir duas participações ao mesmo tempo). Ao encerrar, a API marca `usuarios.respondeu` e
    apaga `usuario_id` na mesma transação: daí em diante não há como saber de quem é a participação.
    """

    __tablename__ = "participacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), unique=True)
    status: Mapped[str] = mapped_column(String(20), default="em_andamento")  # em_andamento | concluida | inelegivel
    iniciada_em: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    concluida_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    tempo_resposta_segundos: Mapped[int | None]
    atencao_ok: Mapped[bool | None]  # resultado da checagem de atenção (6.A), calculado ao concluir
    # Ordem sorteada para cada grupo aleatório, ex.: {"bloco5": ["5.3", "5.1", "5.4", "5.2"]}
    ordem_aleatoria: Mapped[dict | None] = mapped_column(Json)

    usuario: Mapped[Usuario | None] = relationship(back_populates="participacao")
    respostas: Mapped[list["Resposta"]] = relationship(
        back_populates="participacao", cascade="all, delete-orphan"
    )


class Resposta(Base):
    """Formato longo: uma linha por valor respondido.

    - unica:    1 linha com opcao_id
    - multipla: 1 linha por opção marcada
    - matriz:   1 linha por subitem (subitem_id + opcao_id)
    - aberta:   1 linha com texto
    `texto` também guarda o "Outra: ____". `valor` é cópia de opcoes.valor, para facilitar a análise.
    """

    __tablename__ = "respostas"
    __table_args__ = (
        UniqueConstraint(
            "participacao_id",
            "pergunta_id",
            "subitem_id",
            "opcao_id",
            postgresql_nulls_not_distinct=True,
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    participacao_id: Mapped[int] = mapped_column(ForeignKey("participacoes.id"), index=True)
    pergunta_id: Mapped[int] = mapped_column(ForeignKey("perguntas.id"))
    subitem_id: Mapped[int | None] = mapped_column(ForeignKey("subitens.id"))
    opcao_id: Mapped[int | None] = mapped_column(ForeignKey("opcoes.id"))
    valor: Mapped[int | None]
    texto: Mapped[str | None] = mapped_column(Text)
    respondida_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    participacao: Mapped[Participacao] = relationship(back_populates="respostas")
    pergunta: Mapped[Pergunta] = relationship()
    opcao: Mapped[Opcao | None] = relationship()
