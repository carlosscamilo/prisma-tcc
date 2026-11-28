import { useState } from 'react'
import { Link } from 'react-router-dom'
import AlertaErro from '../components/AlertaErro.jsx'
import AuthLayout from '../components/AuthLayout.jsx'
import AvisoSucesso from '../components/AvisoSucesso.jsx'
import Button from '../components/Button.jsx'
import FormField from '../components/FormField.jsx'
import { pedirRedefinicaoSenha } from '../services/auth.js'
import { cpfValido, formatCpf, onlyDigits } from '../utils/cpf.js'

// "Esqueci minha senha": pede o CPF (a pessoa pode não lembrar o e-mail cadastrado),
// envia o link para o e-mail da conta e mostra esse e-mail mascarado (ex.: lu*****@exemplo.com).
function RecuperarSenha() {
  const [cpf, setCpf] = useState('')
  const [erroCpf, setErroCpf] = useState('')
  const [erroGeral, setErroGeral] = useState('')
  const [enviado, setEnviado] = useState(null)
  const [enviando, setEnviando] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    setErroGeral('')
    if (!cpfValido(cpf)) {
      setErroCpf('Informe um CPF válido.')
      return
    }
    setErroCpf('')

    setEnviando(true)
    try {
      setEnviado(await pedirRedefinicaoSenha({ cpf: onlyDigits(cpf) }))
    } catch (erro) {
      // 404 (CPF sem conta) e erros de validação aparecem no próprio campo
      if (erro.status === 404) setErroCpf(erro.message)
      else if (erro.errosCampos?.cpf) setErroCpf(erro.errosCampos.cpf)
      else setErroGeral(erro.message)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <AuthLayout
      title="Esqueceu a senha?"
      subtitle="Informe o CPF da sua conta e enviaremos um link para o e-mail cadastrado."
      carregando={enviando}
      mensagemCarregando="Enviando o link..."
    >
      <form onSubmit={handleSubmit} noValidate className="relative">
        <div className="space-y-3 sm:space-y-5">
          <AlertaErro>{erroGeral}</AlertaErro>
          {enviado ? (
            <div key="enviado" className="animate-entrar space-y-5">
              <AvisoSucesso>
                Enviamos um link para <strong className="font-semibold">{enviado.email_mascarado}</strong>.
              </AvisoSucesso>
              <p className="text-sm text-slate-500">
                Abra o e-mail e clique no link para criar uma nova senha. Ele vale por 30 minutos e
                pode ser usado uma única vez. Não chegou?{' '}
                <strong className="font-semibold text-slate-700">Confira a caixa de spam.</strong>
              </p>
            </div>
          ) : (
            <>
              <FormField
                label="CPF"
                required
                inputMode="numeric"
                autoComplete="username"
                placeholder="000.000.000-00"
                value={cpf}
                onChange={(e) => setCpf(formatCpf(e.target.value))}
                error={erroCpf}
              />
              {erroCpf.startsWith('Não encontramos') && (
                <p className="text-sm text-slate-500">
                  Confira os números ou{' '}
                  <Link to="/cadastro" className="font-semibold text-primary hover:underline">
                    crie uma conta
                  </Link>
                  .
                </p>
              )}
            </>
          )}
        </div>

        {/* Mesmo posicionamento do botão nas telas de login e cadastro */}
        <div className="mt-6 sm:mt-10 lg:absolute lg:inset-x-0 lg:top-full lg:mt-[clamp(1.5rem,11dvh,7.5rem)]">
          {!enviado && (
            <Button type="submit" disabled={enviando}>
              {enviando ? 'Enviando...' : 'Enviar link'}
            </Button>
          )}

          <p className="mt-4 text-center text-sm text-slate-500 sm:mt-6">
            Lembrou a senha?{' '}
            <Link to="/login" className="font-semibold text-primary hover:underline">
              Voltar para o login
            </Link>
          </p>
        </div>
      </form>
    </AuthLayout>
  )
}

export default RecuperarSenha
