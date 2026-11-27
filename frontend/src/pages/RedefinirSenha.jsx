import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import AlertaErro from '../components/AlertaErro.jsx'
import AuthLayout from '../components/AuthLayout.jsx'
import AvisoSucesso from '../components/AvisoSucesso.jsx'
import Button from '../components/Button.jsx'
import FormField from '../components/FormField.jsx'
import { useAuth } from '../contexts/AuthContext.jsx'
import { redefinirSenha } from '../services/auth.js'

const MIN_SENHA = 8
const MAX_SENHA = 128

// O link do e-mail traz o token no fragmento: /redefinir-senha#token=...
function lerTokenDoLink() {
  return new URLSearchParams(window.location.hash.slice(1)).get('token')
}

function RedefinirSenha() {
  const [token] = useState(lerTokenDoLink)

  // Depois de lido, tira o token da barra de endereço para não ficar no histórico nem aparecer
  // em prints. Fica fora do useState porque o React chama o inicializador duas vezes em desenvolvimento.
  useEffect(() => {
    if (window.location.hash) window.history.replaceState(null, '', window.location.pathname)
  }, [])
  const [form, setForm] = useState({ senha: '', confirmarSenha: '' })
  const [errors, setErrors] = useState({})
  const [erroGeral, setErroGeral] = useState('')
  const [linkInvalido, setLinkInvalido] = useState(!token)
  const [concluido, setConcluido] = useState('')
  const [enviando, setEnviando] = useState(false)
  const { sessao, sair } = useAuth()

  function validate() {
    const newErrors = {}
    if (form.senha.length < MIN_SENHA) newErrors.senha = `A senha deve ter pelo menos ${MIN_SENHA} caracteres.`
    else if (form.senha.length > MAX_SENHA) newErrors.senha = `A senha deve ter no máximo ${MAX_SENHA} caracteres.`
    if (form.confirmarSenha !== form.senha) newErrors.confirmarSenha = 'As senhas não coincidem.'
    return newErrors
  }

  async function handleSubmit(event) {
    event.preventDefault()
    const newErrors = validate()
    setErrors(newErrors)
    setErroGeral('')
    if (Object.keys(newErrors).length > 0) return

    setEnviando(true)
    try {
      const resposta = await redefinirSenha({ token, senha: form.senha })
      // A troca derruba todos os logins da conta, inclusive o deste navegador, se houver
      if (sessao) sair()
      setConcluido(resposta.mensagem)
    } catch (erro) {
      if (erro.status === 400) setLinkInvalido(true)
      setErroGeral(erro.message)
      setErrors(erro.errosCampos ?? {})
    } finally {
      setEnviando(false)
    }
  }

  if (concluido) {
    return (
      <AuthLayout key="concluido" title="Senha alterada" subtitle="Você já pode entrar com a nova senha.">
        <div className="space-y-6">
          <AvisoSucesso>{concluido}</AvisoSucesso>
          <Link
            to="/login"
            className="block w-full rounded-lg bg-primary px-4 py-3 text-center font-semibold text-white transition hover:bg-primary-700"
          >
            Ir para o login
          </Link>
        </div>
      </AuthLayout>
    )
  }

  if (linkInvalido) {
    return (
      <AuthLayout key="invalido" title="Link inválido" subtitle="Este link não pode mais ser usado.">
        <div className="space-y-6">
          <AlertaErro>
            {erroGeral || 'O link está incompleto, expirou ou já foi usado. Peça um novo.'}
          </AlertaErro>
          <Link
            to="/recuperar-senha"
            className="block w-full rounded-lg bg-primary px-4 py-3 text-center font-semibold text-white transition hover:bg-primary-700"
          >
            Pedir um novo link
          </Link>
        </div>
      </AuthLayout>
    )
  }

  return (
    <AuthLayout
      key="formulario"
      title="Crie uma nova senha"
      subtitle="Escolha a senha que vai usar para entrar na pesquisa."
      carregando={enviando}
      mensagemCarregando="Salvando a nova senha..."
    >
      <form onSubmit={handleSubmit} noValidate className="relative">
        <div className="space-y-3 sm:space-y-5">
          <AlertaErro>{erroGeral}</AlertaErro>
          <FormField
            label="Nova senha"
            required
            type="password"
            autoComplete="new-password"
            placeholder={`Mín. ${MIN_SENHA} caracteres`}
            value={form.senha}
            onChange={(e) => setForm({ ...form, senha: e.target.value })}
            error={errors.senha}
          />
          <FormField
            label="Confirmar nova senha"
            required
            type="password"
            autoComplete="new-password"
            placeholder="Repita a senha"
            value={form.confirmarSenha}
            onChange={(e) => setForm({ ...form, confirmarSenha: e.target.value })}
            error={errors.confirmarSenha}
          />
        </div>

        <div className="mt-6 sm:mt-10 lg:absolute lg:inset-x-0 lg:top-full lg:mt-[clamp(1.5rem,11dvh,7.5rem)]">
          <Button type="submit" disabled={enviando}>
            {enviando ? 'Salvando...' : 'Salvar nova senha'}
          </Button>
        </div>
      </form>
    </AuthLayout>
  )
}

export default RedefinirSenha
