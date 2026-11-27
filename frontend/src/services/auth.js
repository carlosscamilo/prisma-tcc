import { requisicao } from './api.js'

export function login({ cpf, senha, lembrar }) {
  return requisicao('/auth/login', { metodo: 'POST', corpo: { cpf, senha, lembrar } })
}

export function cadastrar({ nome, cpf, email, senha }) {
  return requisicao('/auth/cadastro', { metodo: 'POST', corpo: { nome, cpf, email, senha } })
}

export function buscarUsuarioLogado() {
  return requisicao('/usuarios/me')
}

export function pedirRedefinicaoSenha({ cpf }) {
  return requisicao('/auth/recuperar-senha', { metodo: 'POST', corpo: { cpf } })
}

export function redefinirSenha({ token, senha }) {
  return requisicao('/auth/redefinir-senha', { metodo: 'POST', corpo: { token, senha } })
}
