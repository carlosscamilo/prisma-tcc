"""Estrutura inicial: usuários, questionário v1 e respostas.

Revisão: 0001
Anterior: nenhuma (primeira versão do banco)
Criada em: 2026-11-25

Esta migração cria o banco do zero. Ela substitui o protótipo anterior, que tinha
`alternativas` (com gabarito) e `nota` em `participacoes`: aquele modelo era de um quiz, e o
questionário v1 (trabalho escrito/questionario_v1.md) é um levantamento sem resposta certa.

Ordem de criação (por causa das chaves estrangeiras):
    usuarios → modulos → escalas → perguntas → opcoes, subitens → participacoes → respostas

Só a ESTRUTURA é criada aqui. O CONTEÚDO (texto das perguntas) é carregado por app/seed.py,
para que corrigir um texto antes da coleta não exija uma migração nova.
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

# JSONB no PostgreSQL (permite consultar dentro do JSON); JSON comum nos outros bancos (testes)
Json = sa.JSON().with_variant(postgresql.JSONB(), "postgresql")


def upgrade() -> None:
    # ------------------------------------------------------------------
    # usuarios: conta de acesso ao sistema.
    # Anonimato: CPF e e-mail identificam a pessoa, por isso o vínculo com `participacoes` é
    # apagado quando a participação termina (ver participacoes.usuario_id). Esta tabela não pode
    # guardar nada que permita refazer o vínculo por cruzamento, como horários.
    # ------------------------------------------------------------------
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nome", sa.String(150), nullable=False),
        sa.Column("cpf", sa.String(11), nullable=False),  # só dígitos, validado na API
        sa.Column("email", sa.String(254), nullable=False),  # guardado em minúsculas
        sa.Column("senha_hash", sa.String(255), nullable=False),  # Argon2, nunca a senha
        # Só a data: com a hora exata do cadastro daria para achar a participação iniciada logo depois
        sa.Column("criado_em", sa.Date(), server_default=sa.func.current_date(), nullable=False),
        # Já participou (concluiu ou foi encerrado no filtro/TCLE)? Impede uma segunda participação
        # depois que o vínculo é apagado. Só sim/não, sem data, de propósito.
        sa.Column("respondeu", sa.Boolean(), server_default=sa.false(), nullable=False),
        # Última redefinição de senha ("esqueci minha senha"). Logins emitidos antes disso deixam
        # de valer, para derrubar quem estivesse usando a senha antiga. Não ajuda a refazer o
        # vínculo com as respostas: não tem relação com o momento em que a pessoa respondeu.
        sa.Column("senha_alterada_em", sa.DateTime(timezone=True)),
    )
    op.create_index("ix_usuarios_cpf", "usuarios", ["cpf"], unique=True)
    op.create_index("ix_usuarios_email", "usuarios", ["email"], unique=True)

    # ==================================================================
    # ESTRUTURA DO QUESTIONÁRIO (preenchida por app/seed.py)
    # Regra: depois que houver respostas, não editar nem apagar estas linhas;
    # desativar a pergunta (ativa = false) e criar outra.
    # ==================================================================

    # modulos: os blocos 0 a 7 do questionário.
    op.create_table(
        "modulos",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("ordem", sa.Integer(), nullable=False, unique=True),  # 0 a 7
        sa.Column("titulo", sa.String(150), nullable=False),
        sa.Column("descricao", sa.Text(), nullable=False),  # texto curto mostrado ao respondente
    )

    # escalas: conjuntos de opções reutilizados por várias perguntas
    # (concordancia, frequencia, confianca, mudanca, quem_faz, delegacao_tarefa, atribuicao).
    op.create_table(
        "escalas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("codigo", sa.String(40), nullable=False, unique=True),
    )

    # perguntas: uma linha por pergunta do documento (as matrizes são UMA pergunta com subitens).
    op.create_table(
        "perguntas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("modulo_id", sa.Integer(), sa.ForeignKey("modulos.id"), nullable=False),
        # Mesmo código do documento ("2.4", "6.A"): é por ele que o seed reconhece a pergunta
        sa.Column("codigo", sa.String(10), nullable=False, unique=True),
        # Ordem global; o seed usa múltiplos de 10 para deixar espaço para inserções
        sa.Column("ordem", sa.Integer(), nullable=False, unique=True),
        # unica | multipla | matriz | aberta
        sa.Column("tipo", sa.String(10), nullable=False),
        sa.Column("enunciado", sa.Text(), nullable=False),
        sa.Column("instrucao", sa.Text()),  # ex.: "Marque todas que se aplicam."
        # De onde vêm as opções (no máximo uma das três fontes):
        #   escala_id    → escala compartilhada
        #   opcoes_de_id → as opções que a pessoa marcou em outra pergunta (1.3 ← 1.2)
        #   nenhuma      → opções próprias, em `opcoes.pergunta_id`
        sa.Column("escala_id", sa.Integer(), sa.ForeignKey("escalas.id")),
        sa.Column("opcoes_de_id", sa.Integer(), sa.ForeignKey("perguntas.id")),
        # Exibição condicional, ex.: {"pergunta": "1.2", "alguma_opcao": ["ide_agente", "agente_terminal"]}
        sa.Column("condicao", Json),
        # Perguntas do mesmo grupo aparecem em ordem sorteada por participante (5.1 a 5.4)
        sa.Column("grupo_aleatorio", sa.String(30)),
        # Checagem de atenção (6.A): valor da opção correta. Nunca sai da API.
        sa.Column("valor_esperado", sa.Integer()),
        sa.Column("obrigatoria", sa.Boolean(), nullable=False),  # abertas são opcionais
        sa.Column("ativa", sa.Boolean(), nullable=False),  # false = não aparece mais no formulário
    )

    # opcoes: opções de resposta. Cada opção pertence a UMA escala OU a UMA pergunta.
    op.create_table(
        "opcoes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("escala_id", sa.Integer(), sa.ForeignKey("escalas.id")),
        sa.Column("pergunta_id", sa.Integer(), sa.ForeignKey("perguntas.id")),
        sa.Column("ordem", sa.Integer(), nullable=False),  # ordem de exibição
        sa.Column("codigo", sa.String(40)),  # nome estável, usado em condições (ex.: "ide_agente")
        sa.Column("rotulo", sa.Text(), nullable=False),  # texto mostrado
        sa.Column("rotulo_curto", sa.String(80)),  # substitui [ferramenta] nos enunciados (só 1.2)
        # Número usado na análise (1 a 5 nas escalas; 0–100 no 2.3).
        # NULL = fora da escala ("Não sei", "Não faço essa tarefa"), para não entrar em médias.
        sa.Column("valor", sa.Integer()),
        sa.Column("permite_texto", sa.Boolean(), nullable=False),  # "Outra: ____"
        sa.Column("exclusiva", sa.Boolean(), nullable=False),  # "Nenhuma dessas"
        sa.Column("encerra", sa.Boolean(), nullable=False),  # TCLE recusado, filtro "Não"
        sa.CheckConstraint("(escala_id IS NULL) <> (pergunta_id IS NULL)", name="opcao_tem_um_dono"),
    )

    # subitens: linhas das perguntas em matriz (2.4, 2.7, 2.8, 3, 4.2, 5.3).
    # O código já é o nome da variável na análise ("2.4a", "3.1", "5.3c").
    op.create_table(
        "subitens",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("pergunta_id", sa.Integer(), sa.ForeignKey("perguntas.id"), nullable=False),
        sa.Column("ordem", sa.Integer(), nullable=False),
        sa.Column("codigo", sa.String(10), nullable=False, unique=True),
        sa.Column("texto", sa.Text(), nullable=False),
    )

    # ==================================================================
    # RESPOSTAS
    # ==================================================================

    # participacoes: uma por pessoa.
    # ANONIMATO: usuario_id só fica preenchido enquanto a pessoa responde (para retomar de onde
    # parou e impedir duas participações abertas; UNIQUE garante isso no banco). Ao concluir ou
    # ser encerrada, a API marca usuarios.respondeu = true e apaga usuario_id na MESMA transação.
    # Depois disso ninguém, nem quem administra o banco, sabe de quem é a participação.
    op.create_table(
        "participacoes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id"), unique=True),
        # em_andamento → concluida (POST /concluir) ou inelegivel (escolheu uma opção que encerra)
        sa.Column("status", sa.String(20), nullable=False),
        sa.Column("iniciada_em", sa.DateTime(timezone=True), nullable=False),
        sa.Column("concluida_em", sa.DateTime(timezone=True)),
        sa.Column("tempo_resposta_segundos", sa.Integer()),
        # Resultado da checagem de atenção; false = excluir da análise
        sa.Column("atencao_ok", sa.Boolean()),
        # Ordem sorteada no início, ex.: {"bloco5": ["5.3", "5.1", "5.4", "5.2"]}
        # (permite testar efeito de ordem na análise)
        sa.Column("ordem_aleatoria", Json),
    )

    # respostas: formato longo, UMA LINHA POR VALOR respondido.
    #   unica    → 1 linha com opcao_id
    #   multipla → 1 linha por opção marcada
    #   matriz   → 1 linha por subitem (subitem_id + opcao_id)
    #   aberta   → 1 linha com texto
    # `texto` também guarda o "Outra: ____"; `valor` é cópia de opcoes.valor no momento da resposta.
    # Reenviar uma pergunta apaga as linhas dela e grava de novo (a API faz isso).
    op.create_table(
        "respostas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("participacao_id", sa.Integer(), sa.ForeignKey("participacoes.id"), nullable=False),
        sa.Column("pergunta_id", sa.Integer(), sa.ForeignKey("perguntas.id"), nullable=False),
        sa.Column("subitem_id", sa.Integer(), sa.ForeignKey("subitens.id")),
        sa.Column("opcao_id", sa.Integer(), sa.ForeignKey("opcoes.id")),
        sa.Column("valor", sa.Integer()),
        sa.Column("texto", sa.Text()),
        # Hora em que o bloco foi salvo: mostra até onde cada pessoa chegou (abandono no piloto)
        sa.Column("respondida_em", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        # Impede gravar a mesma resposta duas vezes. NULLS NOT DISTINCT (PostgreSQL 15+) faz
        # dois NULL contarem como iguais, senão pergunta aberta/única poderia repetir.
        sa.UniqueConstraint(
            "participacao_id", "pergunta_id", "subitem_id", "opcao_id",
            postgresql_nulls_not_distinct=True,
        ),
    )
    op.create_index("ix_respostas_participacao_id", "respostas", ["participacao_id"])


def downgrade() -> None:
    # Ordem inversa da criação. Apaga TODOS os dados.
    op.drop_index("ix_respostas_participacao_id", table_name="respostas")
    op.drop_table("respostas")
    op.drop_table("participacoes")
    op.drop_table("subitens")
    op.drop_table("opcoes")
    op.drop_table("perguntas")
    op.drop_table("escalas")
    op.drop_table("modulos")
    op.drop_index("ix_usuarios_email", table_name="usuarios")
    op.drop_index("ix_usuarios_cpf", table_name="usuarios")
    op.drop_table("usuarios")
