import { useState } from 'react'
import { Link } from 'react-router-dom'
import AlertaErro from '../components/AlertaErro.jsx'
import AuthLayout from '../components/AuthLayout.jsx'
import Button from '../components/Button.jsx'
import FormField from '../components/FormField.jsx'
import { useAuth } from '../contexts/AuthContext.jsx'
import { cpfValido, formatCpf, onlyDigits } from '../utils/cpf.js'

function Login() {
  const [form, setForm] = useState({ cpf: '', senha: '', lembrar: false })
  const [errors, setErrors] = useState({})
  const [erroGeral, setErroGeral] = useState('')
  const [enviando, setEnviando] = useState(false)
  const { entrar } = useAuth()

  function validate() {
    const newErrors = {}
    if (!cpfValido(form.cpf)) newErrors.cpf = 'Informe um CPF válido.'
    if (!form.senha) newErrors.senha = 'Informe sua senha.'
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
      // Ao entrar, a RotaPublica redireciona para /inicio (ou para a página de origem)
      await entrar({ cpf: onlyDigits(form.cpf), senha: form.senha, lembrar: form.lembrar })
    } catch (erro) {
      setErroGeral(erro.message)
      setErrors(erro.errosCampos ?? {})
      setEnviando(false)
    }
  }

  return (
    <AuthLayout
      title="Acesse a sua conta"
      subtitle="Entre para responder ou continuar a pesquisa de onde parou."
      carregando={enviando}
      mensagemCarregando="Entrando..."
    >
      <form onSubmit={handleSubmit} noValidate className="relative">
        <div className="space-y-3 sm:space-y-5">
          <AlertaErro>{erroGeral}</AlertaErro>
          <FormField
            label="CPF"
            required
            inputMode="numeric"
            autoComplete="username"
            placeholder="000.000.000-00"
            value={form.cpf}
            onChange={(e) => setForm({ ...form, cpf: formatCpf(e.target.value) })}
            error={errors.cpf}
          />
          <FormField
            label="Senha"
            required
            type="password"
            autoComplete="current-password"
            placeholder="Digite sua senha"
            value={form.senha}
            onChange={(e) => setForm({ ...form, senha: e.target.value })}
            error={errors.senha}
          />

          <div className="flex items-center justify-between">
            <label className="flex cursor-pointer items-center gap-2 text-sm text-slate-600">
              <input
                type="checkbox"
                checked={form.lembrar}
                onChange={(e) => setForm({ ...form, lembrar: e.target.checked })}
                className="size-4 cursor-pointer rounded border-slate-300 accent-primary"
              />
              Lembrar-me
            </label>
            <Link to="/recuperar-senha" className="text-sm font-semibold text-primary hover:underline">
              Esqueceu a senha?
            </Link>
          </div>
        </div>

        {/* No desktop o botão fica fora do fluxo para que apenas os campos
            sejam centralizados em relação ao texto do meio da parte roxa */}
        <div className="mt-6 sm:mt-10 lg:absolute lg:inset-x-0 lg:top-full lg:mt-[clamp(1.5rem,11dvh,7.5rem)]">
          <Button type="submit" disabled={enviando}>
            {enviando ? 'Entrando...' : 'Entrar na plataforma'}
          </Button>

          <p className="mt-4 text-center text-sm text-slate-500 sm:mt-6">
            Não tem conta?{' '}
            <Link to="/cadastro" className="font-semibold text-primary hover:underline">
              Criar sua conta
            </Link>
          </p>
        </div>
      </form>
    </AuthLayout>
  )
}

export default Login
