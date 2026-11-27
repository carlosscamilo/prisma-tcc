import { createContext, useCallback, useContext, useEffect, useState } from 'react'
import { definirAoNaoAutorizado, definirToken } from '../services/api.js'
import * as authApi from '../services/auth.js'

// Sessão = { token, usuario }. Com "Lembrar-me" fica no localStorage (sobrevive ao fechar o
// navegador); sem ele, no sessionStorage (dura até fechar a aba).
const CHAVE_SESSAO = 'prisma:sessao'

function armazenamentos() {
  try {
    return [localStorage, sessionStorage]
  } catch {
    return []
  }
}

function lerSessao() {
  for (const armazenamento of armazenamentos()) {
    try {
      const sessao = JSON.parse(armazenamento.getItem(CHAVE_SESSAO))
      if (sessao?.token && sessao?.usuario) return { ...sessao, lembrar: armazenamento === localStorage }
    } catch {
      // sessão corrompida: ignora
    }
  }
  return null
}

function gravarSessao({ token, usuario, lembrar }) {
  apagarSessao()
  try {
    const armazenamento = lembrar ? localStorage : sessionStorage
    armazenamento.setItem(CHAVE_SESSAO, JSON.stringify({ token, usuario }))
  } catch {
    // sem armazenamento: a sessão vale só enquanto a página estiver aberta
  }
}

function apagarSessao() {
  for (const armazenamento of armazenamentos()) {
    try {
      armazenamento.removeItem(CHAVE_SESSAO)
    } catch {
      // nada a apagar
    }
  }
}

const sessaoInicial = lerSessao()
definirToken(sessaoInicial?.token ?? null)

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [sessao, setSessao] = useState(sessaoInicial)
  // Enquanto confere no backend se o token salvo ainda vale
  const [validando, setValidando] = useState(sessaoInicial !== null)
  // Clicou em "Sair" (true) ou a sessão expirou (false). Só na expiração vale voltar,
  // depois do login, para a tela em que a pessoa estava.
  const [saidaVoluntaria, setSaidaVoluntaria] = useState(false)

  const sair = useCallback(({ voluntaria = false } = {}) => {
    apagarSessao()
    definirToken(null)
    setSaidaVoluntaria(voluntaria)
    setSessao(null)
  }, [])

  const entrar = useCallback(async ({ cpf, senha, lembrar }) => {
    const resposta = await authApi.login({ cpf, senha, lembrar })
    const novaSessao = { token: resposta.access_token, usuario: resposta.usuario, lembrar }
    definirToken(novaSessao.token)
    gravarSessao(novaSessao)
    setSessao(novaSessao)
  }, [])

  const cadastrar = useCallback(
    async (dados) => {
      await authApi.cadastrar(dados)
      await entrar({ cpf: dados.cpf, senha: dados.senha, lembrar: false })
    },
    [entrar],
  )

  useEffect(() => {
    definirAoNaoAutorizado(() => sair())
    return () => definirAoNaoAutorizado(null)
  }, [sair])

  // Ao abrir a aplicação com uma sessão salva, confirma o token e atualiza os dados do usuário
  useEffect(() => {
    if (!sessaoInicial) return

    authApi
      .buscarUsuarioLogado()
      .then((usuario) => {
        const atualizada = { ...sessaoInicial, usuario }
        gravarSessao(atualizada)
        setSessao(atualizada)
      })
      .catch(() => {
        // 401 já encerra a sessão via definirAoNaoAutorizado; outros erros (ex.: API fora do ar)
        // mantêm a sessão salva para não deslogar a pessoa à toa
      })
      .finally(() => setValidando(false))
  }, [])

  return (
    <AuthContext.Provider value={{ sessao, usuario: sessao?.usuario ?? null, validando, saidaVoluntaria, entrar, cadastrar, sair }}>
      {children}
    </AuthContext.Provider>
  )
}

// eslint-disable-next-line react-refresh/only-export-components
export function useAuth() {
  const contexto = useContext(AuthContext)
  if (!contexto) throw new Error('useAuth precisa estar dentro de <AuthProvider>')
  return contexto
}
