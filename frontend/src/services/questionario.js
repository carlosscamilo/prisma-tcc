import { requisicao } from './api.js'

// { encerrada: boolean }: depois do fim da coleta, o site não aceita cadastros nem respostas
export function obterColeta() {
  return requisicao('/coleta')
}

// Estrutura completa: módulos, escalas e perguntas ativas
export function obterQuestionario() {
  return requisicao('/questionario')
}

// { status: 'nao_iniciada' | 'em_andamento' | 'encerrada', ... }
export function obterParticipacao() {
  return requisicao('/questionario/participacao')
}

// Marca o início e sorteia a ordem dos grupos aleatórios. Chamar de novo não reinicia nada.
// Responde 409 se a pessoa já participou.
export function iniciarParticipacao() {
  return requisicao('/questionario/iniciar', { metodo: 'POST' })
}

export function salvarRespostas(respostas) {
  return requisicao('/questionario/respostas', { metodo: 'PUT', corpo: { respostas } })
}

export function concluirParticipacao() {
  return requisicao('/questionario/concluir', { metodo: 'POST' })
}
