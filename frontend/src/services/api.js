const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api'

// Mensagens em português para os erros de validação (422) de cada campo
const MENSAGENS_CAMPOS = {
  nome: 'Informe seu nome completo.',
  cpf: 'Informe um CPF válido.',
  email: 'Informe um e-mail válido.',
  senha: 'A senha deve ter pelo menos 8 caracteres.',
}

export class ApiError extends Error {
  constructor(status, mensagem, errosCampos = {}) {
    super(mensagem)
    this.status = status
    this.errosCampos = errosCampos
  }
}

let tokenAtual = null
let aoNaoAutorizado = null

export function definirToken(token) {
  tokenAtual = token
}

// Chamado quando uma requisição autenticada volta 401 (token expirado ou inválido)
export function definirAoNaoAutorizado(callback) {
  aoNaoAutorizado = callback
}

function errosDeCampo(detail) {
  if (!Array.isArray(detail)) return {}

  const erros = {}
  for (const erro of detail) {
    const campo = erro.loc?.at(-1)
    if (typeof campo !== 'string' || erros[campo]) continue
    // Mensagens próprias do backend chegam como "Value error, <mensagem>"
    if (erro.msg?.startsWith('Value error, ')) erros[campo] = erro.msg.slice('Value error, '.length)
    // Tamanho máximo não pode cair na mensagem padrão do campo (ex.: "pelo menos 8 caracteres")
    else if (erro.type === 'string_too_long') erros[campo] = 'Texto longo demais.'
    else erros[campo] = MENSAGENS_CAMPOS[campo] ?? 'Valor inválido.'
  }
  return erros
}

export async function requisicao(caminho, { metodo = 'GET', corpo } = {}) {
  const autenticada = Boolean(tokenAtual)
  let resposta

  try {
    resposta = await fetch(`${API_URL}${caminho}`, {
      method: metodo,
      headers: {
        'Content-Type': 'application/json',
        ...(autenticada && { Authorization: `Bearer ${tokenAtual}` }),
      },
      body: corpo === undefined ? undefined : JSON.stringify(corpo),
    })
  } catch {
    throw new ApiError(0, 'Não foi possível conectar ao servidor. Tente novamente em instantes.')
  }

  const dados = await resposta.json().catch(() => null)

  if (!resposta.ok) {
    if (resposta.status === 401 && autenticada) aoNaoAutorizado?.()

    const detail = dados?.detail
    const mensagem =
      typeof detail === 'string'
        ? detail
        : resposta.status === 422
          ? 'Verifique os campos destacados.'
          : 'Não foi possível concluir a operação. Tente novamente.'
    throw new ApiError(resposta.status, mensagem, errosDeCampo(detail))
  }

  return dados
}
