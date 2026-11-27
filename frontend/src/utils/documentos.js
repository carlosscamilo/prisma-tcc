import { POLITICA_PRIVACIDADE, TITULO_POLITICA } from '../conteudo/politicaPrivacidade.js'

export const CODIGO_TERMO = '0.1'
export const TEXTO_ACEITE = 'Li e estou de acordo com o Termo de Uso e Política de Privacidade'

// Cópia em .txt, gerada no navegador (subtítulos "## " viram caixa alta)
function baixarTexto(nomeArquivo, titulo, corpo, final = '') {
  const linhas = (corpo ?? '')
    .split('\n')
    .map((linha) => (linha.startsWith('## ') ? linha.slice(3).toUpperCase() : linha))
    .join('\r\n')
  const texto = `${titulo.toUpperCase()}\r\n\r\n${linhas}\r\n${final ? `\r\n${final}\r\n` : ''}`
  // BOM para o Bloco de Notas e outros editores abrirem os acentos corretamente
  const arquivo = new Blob(['\uFEFF', texto], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(arquivo)
  const link = document.createElement('a')
  link.href = url
  link.download = nomeArquivo
  document.body.appendChild(link)
  link.click()
  link.remove()
  URL.revokeObjectURL(url)
}

export function baixarTermo(termo) {
  baixarTexto('termo-de-consentimento-prisma.txt', termo.enunciado, termo.instrucao, `Aceite: "${TEXTO_ACEITE}".`)
}

export function baixarPolitica() {
  baixarTexto('politica-de-privacidade-prisma.txt', TITULO_POLITICA, POLITICA_PRIVACIDADE)
}
