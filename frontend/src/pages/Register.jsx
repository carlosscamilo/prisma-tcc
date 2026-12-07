import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import AlertaErro from '../components/AlertaErro.jsx'
import AuthLayout from '../components/AuthLayout.jsx'
import Button from '../components/Button.jsx'
import FormField from '../components/FormField.jsx'
import { useAuth } from '../contexts/AuthContext.jsx'
import { obterColeta } from '../services/questionario.js'
import { cpfValido, formatCpf, onlyDigits } from '../utils/cpf.js'

const initialForm = { nome: '', cpf: '', email: '', senha: '', confirmarSenha: '' }

// Mesmos limites do backend (app/schemas.py e app/models.py)
const MAX_NOME = 150
const MAX_EMAIL = 254
const MIN_SENHA = 8
const MAX_SENHA = 128

function Register() {
  const [form, setForm] = useState(initialForm)
  const [errors, setErrors] = useState({})
  const [erroGeral, setErroGeral] = useState('')
  const [enviando, setEnviando] = useState(false)
  const [coletaEncerrada, setColetaEncerrada] = useState(false)
  const { cadastrar } = useAuth()

  // Depois do fim da coleta, o formulário dá lugar a um aviso. Se a consulta falhar, o
  // formulário aparece e a própria API recusa o cadastro com a mesma mensagem.
  useEffect(() => {
    let ativo = true
    obterColeta()
      .then((coleta) => ativo && setColetaEncerrada(coleta.encerrada))
      .catch(() => {})
    return () => {
      ativo = false
    }
  }, [])

  function update(field) {
    return (e) => setForm({ ...form, [field]: e.target.value })
  }

  function validate() {
    const newErrors = {}
    if (form.nome.trim().split(/\s+/).length < 2) newErrors.nome = 'Informe seu nome completo.'
    else if (form.nome.trim().length > MAX_NOME) newErrors.nome = `Use no máximo ${MAX_NOME} caracteres.`
    if (!cpfValido(form.cpf)) newErrors.cpf = 'Informe um CPF válido.'
    if (!/^\S+@\S+\.\S+$/.test(form.email)) newErrors.email = 'Informe um e-mail válido.'
    // Senha sem maxLength no campo: cortar uma senha colada em silêncio cadastraria outra senha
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
      // Cadastra e já entra; a RotaPublica redireciona para /inicio
      await cadastrar({
        nome: form.nome,
        cpf: onlyDigits(form.cpf),
        email: form.email,
        senha: form.senha,
      })
    } catch (erro) {
      const errosCampos = { ...erro.errosCampos }
      // Conflitos (409) viram erro no próprio campo
      if (erro.status === 409 && erro.message.startsWith('CPF')) errosCampos.cpf = erro.message
      else if (erro.status === 409 && erro.message.startsWith('E-mail')) errosCampos.email = erro.message
      else setErroGeral(erro.message)

      setErrors(errosCampos)
      setEnviando(false)
    }
  }

  if (coletaEncerrada) {
    return (
      <AuthLayout
        title="Coleta encerrada"
        subtitle="A pesquisa não está mais recebendo novos cadastros nem respostas. Obrigado pelo interesse!"
      >
        <p className="text-center text-sm text-slate-500">
          Já possui uma conta?{' '}
          <Link to="/login" className="font-semibold text-primary hover:underline">
            Faça login
          </Link>
        </p>
      </AuthLayout>
    )
  }

  return (
    <AuthLayout
      title="Crie a sua conta"
      subtitle="Cadastre-se para participar da pesquisa. Você pode parar e continuar depois de onde parou."
      carregando={enviando}
      mensagemCarregando="Criando sua conta..."
    >
      <form onSubmit={handleSubmit} noValidate className="relative">
        <div className="space-y-3 sm:space-y-5">
          <AlertaErro>{erroGeral}</AlertaErro>
          <FormField
            label="Nome completo"
            required
            autoComplete="name"
            maxLength={MAX_NOME}
            placeholder="Seu nome completo"
            value={form.nome}
            onChange={update('nome')}
            error={errors.nome}
          />

          <div className="grid grid-cols-2 gap-3 sm:grid-cols-[3fr_2fr] sm:gap-4">
            <FormField
              label="E-mail"
              required
              type="email"
              autoComplete="email"
              maxLength={MAX_EMAIL}
              placeholder="seu@email.com"
              value={form.email}
              onChange={update('email')}
              error={errors.email}
            />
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
          </div>

          <div className="grid grid-cols-2 gap-3 sm:gap-4">
            <FormField
              label="Senha"
              required
              type="password"
              autoComplete="new-password"
              placeholder={`${MIN_SENHA}+ caracteres`}
              value={form.senha}
              onChange={update('senha')}
              error={errors.senha}
            />
            <FormField
              label="Confirmar senha"
              required
              type="password"
              autoComplete="new-password"
              placeholder="Repita"
              value={form.confirmarSenha}
              onChange={update('confirmarSenha')}
              error={errors.confirmarSenha}
            />
          </div>
        </div>

        {/* No desktop o botão fica fora do fluxo para que apenas os campos
            sejam centralizados em relação ao texto do meio da parte roxa */}
        <div className="mt-6 sm:mt-10 lg:absolute lg:inset-x-0 lg:top-full lg:mt-[clamp(1.5rem,11dvh,7.5rem)]">
          <Button type="submit" disabled={enviando}>
            {enviando ? 'Criando conta...' : 'Criar minha conta'}
          </Button>

          <p className="mt-4 text-center text-sm text-slate-500 sm:mt-6">
            Já possui uma conta?{' '}
            <Link to="/login" className="font-semibold text-primary hover:underline">
              Faça login
            </Link>
          </p>
        </div>
      </form>
    </AuthLayout>
  )
}

export default Register
