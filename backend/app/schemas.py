from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import AfterValidator, BaseModel, ConfigDict, EmailStr, Field, field_validator

from app.cpf import cpf_valido, somente_digitos


def _validar_cpf(valor: str) -> str:
    cpf = somente_digitos(valor)
    if not cpf_valido(cpf):
        raise ValueError("CPF inválido.")
    return cpf


# Aceita CPF com ou sem máscara ("000.000.000-00") e guarda só os dígitos
CPF = Annotated[str, AfterValidator(_validar_cpf)]


class UsuarioCadastro(BaseModel):
    nome: str = Field(max_length=150)
    cpf: CPF
    email: EmailStr
    senha: str = Field(min_length=8, max_length=128)

    @field_validator("nome")
    @classmethod
    def validar_nome(cls, valor: str) -> str:
        nome = " ".join(valor.split())
        if len(nome.split(" ")) < 2:
            raise ValueError("Informe o nome completo.")
        return nome

    @field_validator("email")
    @classmethod
    def normalizar_email(cls, valor: str) -> str:
        return valor.lower()


class PedidoRedefinicao(BaseModel):
    cpf: CPF  # aceita com ou sem máscara


class LinkEnviado(BaseModel):
    mensagem: str
    email_mascarado: str = Field(description='Ex.: "lu*****@exemplo.com"')


class NovaSenha(BaseModel):
    token: str = Field(max_length=2000)
    senha: str = Field(min_length=8, max_length=128)


class Mensagem(BaseModel):
    mensagem: str


class UsuarioLogin(BaseModel):
    cpf: str
    senha: str
    lembrar: bool = False


class UsuarioPublico(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    cpf: str
    email: str
    criado_em: date


class TokenResposta(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = Field(description="Validade do token em segundos")
    usuario: UsuarioPublico


# ---------- Questionário ----------


class ModuloPublico(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ordem: int
    titulo: str
    descricao: str


class OpcaoPublica(BaseModel):
    """Sem `valor` (usado só na análise). `encerra` vai junto porque o frontend guarda as
    respostas e só envia no fim: precisa saber quando parar (TCLE recusado, filtro "Não")."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str | None
    rotulo: str
    rotulo_curto: str | None
    permite_texto: bool
    exclusiva: bool
    encerra: bool


class EscalaPublica(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str
    opcoes: list[OpcaoPublica]


class SubitemPublico(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str
    texto: str


class PerguntaPublica(BaseModel):
    """Sem `valor_esperado` (gabarito da checagem de atenção)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    modulo_id: int
    codigo: str
    ordem: int
    tipo: Literal["unica", "multipla", "matriz", "aberta"]
    enunciado: str
    instrucao: str | None
    obrigatoria: bool
    escala_id: int | None = Field(description="Se preenchido, as opções estão em `escalas`")
    opcoes_de_id: int | None = Field(description="Opções = as que a pessoa marcou nesta pergunta")
    opcoes: list[OpcaoPublica] = Field(validation_alias="opcoes_proprias")
    subitens: list[SubitemPublico]
    condicao: dict | None
    grupo_aleatorio: str | None


class Questionario(BaseModel):
    modulos: list[ModuloPublico]
    escalas: list[EscalaPublica]
    perguntas: list[PerguntaPublica]


class ItemMatriz(BaseModel):
    subitem_id: int
    opcao_id: int


class RespostaEnvio(BaseModel):
    """Preencha só o campo do tipo da pergunta: unica → opcao_id; multipla → opcoes;
    matriz → itens; aberta → texto. `texto` também acompanha a opção "Outra"."""

    model_config = ConfigDict(from_attributes=True)

    pergunta_id: int
    opcao_id: int | None = None
    opcoes: list[int] | None = None
    itens: list[ItemMatriz] | None = None
    texto: str | None = None


class EnvioRespostas(BaseModel):
    respostas: list[RespostaEnvio] = Field(min_length=1)


class StatusParticipacao(BaseModel):
    # concluida/inelegivel só aparecem na resposta de PUT /respostas e POST /concluir.
    # Depois disso a participação é desvinculada e o status do usuário passa a ser "encerrada".
    status: Literal["nao_iniciada", "em_andamento", "concluida", "inelegivel", "encerrada"]
    iniciada_em: datetime | None = None
    concluida_em: datetime | None = None
    tempo_resposta_segundos: int | None = None
    ordem_aleatoria: dict[str, list[str]] | None = None
