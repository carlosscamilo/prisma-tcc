// Regras do questionário que vem da API (GET /questionario), espelhando as do backend
// (app/respostas.py). As respostas ficam no navegador e só vão para a API no fim.
//
// Formato de `respostas` (chave = id da pergunta):
//   unica    → { opcao_id, texto? }
//   multipla → { opcoes: [ids], texto? }      (texto = "Outra: ____")
//   matriz   → { itens: { [subitemId]: opcaoId } }
//   aberta   → { texto }

export const TAMANHO_MAXIMO_TEXTO = 5000

export function numeroModulo(indice) {
  return String(indice + 1).padStart(2, '0')
}

// Índices para consulta rápida
export function prepararQuestionario({ modulos, escalas, perguntas }) {
  const modulosOrdenados = [...modulos].sort((a, b) => a.ordem - b.ordem)
  return {
    modulos: modulosOrdenados,
    indiceModulo: new Map(modulosOrdenados.map((m, i) => [m.id, i])),
    escalas: new Map(escalas.map((e) => [e.id, e])),
    perguntas: [...perguntas].sort((a, b) => a.ordem - b.ordem),
    porId: new Map(perguntas.map((p) => [p.id, p])),
    porCodigo: new Map(perguntas.map((p) => [p.codigo, p])),
  }
}

function idsEscolhidos(resposta) {
  if (!resposta) return []
  if (Array.isArray(resposta.opcoes)) return resposta.opcoes
  if (resposta.opcao_id != null) return [resposta.opcao_id]
  return []
}

// Opções que a pergunta mostra. Com `opcoes_de` (1.3), são as marcadas na pergunta de origem (1.2);
// a "Outra" aparece com o texto que a pessoa escreveu.
export function opcoesDaPergunta(q, pergunta, respostas) {
  if (pergunta.opcoes_de_id == null) {
    if (pergunta.escala_id != null) return q.escalas.get(pergunta.escala_id)?.opcoes ?? []
    return pergunta.opcoes
  }
  const origem = q.porId.get(pergunta.opcoes_de_id)
  if (!origem) return []
  const marcadas = idsEscolhidos(respostas[origem.id])
  const textoOutra = respostas[origem.id]?.texto?.trim()
  return opcoesDaPergunta(q, origem, respostas)
    .filter((o) => marcadas.includes(o.id))
    .map((o) =>
      o.permite_texto && textoOutra ? { ...o, rotulo: `${o.rotulo}: ${textoOutra}`, rotulo_curto: textoOutra } : o,
    )
}

function opcoesEscolhidas(q, pergunta, respostas) {
  const ids = idsEscolhidos(respostas[pergunta.id])
  return opcoesDaPergunta(q, pergunta, respostas).filter((o) => ids.includes(o.id))
}

// Ex.: 2.7 só aparece para quem marcou um agente no 1.2
function condicaoAtendida(q, pergunta, respostas) {
  const condicao = pergunta.condicao
  if (!condicao) return true
  const origem = q.porCodigo.get(condicao.pergunta)
  if (!origem) return false
  return opcoesEscolhidas(q, origem, respostas).some((o) => condicao.alguma_opcao.includes(o.codigo))
}

// Perguntas na ordem em que a pessoa responde: grupos aleatórios na ordem sorteada pela API
// (ex.: 5.1–5.4) e só as que se aplicam às respostas dadas até agora
export function perguntasVisiveis(q, ordemAleatoria, respostas) {
  const grupos = {}
  for (const p of q.perguntas) {
    if (p.grupo_aleatorio) (grupos[p.grupo_aleatorio] ??= []).push(p.codigo)
  }

  const filas = {}
  for (const [grupo, codigos] of Object.entries(grupos)) {
    const sorteada = ordemAleatoria?.[grupo]
    // Só usa o sorteio se for uma permutação exata do grupo (evita pergunta repetida ou perdida)
    const valida =
      Array.isArray(sorteada) &&
      sorteada.length === codigos.length &&
      [...sorteada].sort().join('|') === [...codigos].sort().join('|')
    filas[grupo] = (valida ? sorteada : codigos).map((c) => q.porCodigo.get(c))
  }

  return q.perguntas
    .map((p) => (p.grupo_aleatorio ? filas[p.grupo_aleatorio].shift() : p))
    .filter((p) => condicaoAtendida(q, p, respostas))
}

function pedeTexto(pergunta, escolhidas) {
  // Na 1.3 (opcoes_de) o texto da "Outra" já foi dado na pergunta de origem
  return pergunta.opcoes_de_id == null && escolhidas.some((o) => o.permite_texto)
}

export function respostaCompleta(q, pergunta, respostas) {
  const resposta = respostas[pergunta.id]

  if (pergunta.tipo === 'aberta') return !pergunta.obrigatoria || Boolean(resposta?.texto?.trim())

  const opcoes = opcoesDaPergunta(q, pergunta, respostas)
  const validas = new Set(opcoes.map((o) => o.id))

  if (pergunta.tipo === 'matriz') {
    return pergunta.subitens.every((s) => validas.has(resposta?.itens?.[s.id]))
  }

  const ids = idsEscolhidos(resposta)
  if (ids.length === 0 || !ids.every((id) => validas.has(id))) return false
  const escolhidas = opcoes.filter((o) => ids.includes(o.id))
  return !pedeTexto(pergunta, escolhidas) || Boolean(resposta.texto?.trim())
}

// TCLE recusado ou "Não" no filtro: a participação termina nesta pergunta
export function respostaEncerra(q, pergunta, respostas) {
  if (pergunta.tipo !== 'unica' && pergunta.tipo !== 'multipla') return false
  return opcoesEscolhidas(q, pergunta, respostas).some((o) => o.encerra)
}

// Corpo do PUT /questionario/respostas, só com as perguntas informadas (que devem estar visíveis)
export function montarEnvio(q, perguntas, respostas) {
  return perguntas.flatMap((pergunta) => {
    const resposta = respostas[pergunta.id]
    const texto = resposta?.texto?.trim() || null

    if (pergunta.tipo === 'aberta') return texto ? [{ pergunta_id: pergunta.id, texto }] : []
    if (pergunta.tipo === 'matriz') {
      return [
        {
          pergunta_id: pergunta.id,
          itens: pergunta.subitens.map((s) => ({ subitem_id: s.id, opcao_id: resposta.itens[s.id] })),
        },
      ]
    }

    const escolhidas = opcoesEscolhidas(q, pergunta, respostas)
    const envio = { pergunta_id: pergunta.id }
    if (pergunta.tipo === 'unica') envio.opcao_id = resposta.opcao_id
    else envio.opcoes = escolhidas.map((o) => o.id)
    if (pedeTexto(pergunta, escolhidas)) envio.texto = texto
    return [envio]
  })
}

// Nome usado no lugar de [ferramenta] nos enunciados: a ferramenta escolhida na pergunta
// que lista as opções marcadas em outra (1.3 ← 1.2)
export function nomeFerramenta(q, respostas) {
  const pergunta = q.perguntas.find((p) => p.opcoes_de_id != null)
  if (!pergunta) return null
  const [escolhida] = opcoesEscolhidas(q, pergunta, respostas)
  return escolhida ? (escolhida.rotulo_curto ?? escolhida.rotulo) : null
}

export function trocarFerramenta(texto, ferramenta) {
  return texto?.replaceAll('[ferramenta]', ferramenta ?? 'ferramenta de IA que você mais usa')
}

// ---------- Progresso guardado no navegador (até o envio final) ----------

function chaveProgresso(usuarioId) {
  return `prisma:questionario:v3:${usuarioId}`
}

export function carregarProgresso(usuarioId) {
  try {
    localStorage.removeItem(`prisma:questionario:${usuarioId}`) // formato antigo, das questões de exemplo
    const salvo = JSON.parse(localStorage.getItem(chaveProgresso(usuarioId)))
    if (salvo && typeof salvo.respostas === 'object' && salvo.respostas !== null) return salvo
  } catch {
    // armazenamento indisponível ou corrompido: começa do zero
  }
  return { atualId: null, respostas: {} }
}

export function salvarProgresso(usuarioId, progresso) {
  try {
    localStorage.setItem(chaveProgresso(usuarioId), JSON.stringify(progresso))
  } catch {
    // sem armazenamento disponível: segue só com o estado em memória
  }
}

export function limparProgresso(usuarioId) {
  try {
    localStorage.removeItem(chaveProgresso(usuarioId))
  } catch {
    // nada a limpar
  }
}
