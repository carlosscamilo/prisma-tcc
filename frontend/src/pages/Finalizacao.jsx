import { ArrowRight, CircleCheck, Info, Lock } from 'lucide-react'
import { Navigate, useLocation, useNavigate } from 'react-router-dom'
import AppFooter from '../components/AppFooter.jsx'
import AppHeader from '../components/AppHeader.jsx'

function Finalizacao() {
  const navigate = useNavigate()
  // Só se chega aqui pelo envio do questionário, que informa como a participação terminou
  const status = useLocation().state?.status
  if (!status) return <Navigate to="/inicio" replace />
  // TCLE recusado ou "Não" na pergunta de filtro
  const inelegivel = status === 'inelegivel'

  function handleVoltarInicio() {
    navigate('/inicio')
  }

  return (
    // Altura exata da tela: o conteúdo se ajusta para caber sem scroll
    // (o scroll do <main> só aparece se a tela for baixa demais)
    <div className="flex h-dvh flex-col bg-slate-50 font-sans">
      <AppHeader />

      <main className="flex min-h-0 flex-1 flex-col overflow-y-auto">
        <div className="animate-entrar mx-auto my-auto w-full max-w-3xl px-4 py-[clamp(0.75rem,3dvh,2.5rem)] sm:px-6">
        <div className="rounded-2xl border border-slate-200 bg-white p-[clamp(1rem,3dvh,2rem)] shadow-sm sm:px-8">
          <header className="text-center">
            {inelegivel ? (
              <div className="mx-auto flex size-18 animate-surgir items-center justify-center rounded-full bg-primary-50 ring-8 ring-primary-50/60 motion-reduce:animate-none alta:size-24">
                <div className="flex size-12 items-center justify-center rounded-full bg-primary shadow-lg shadow-primary/30 alta:size-16">
                  <Info className="size-7 text-white alta:size-9" strokeWidth={2.25} aria-hidden="true" />
                </div>
              </div>
            ) : (
              <div className="mx-auto flex size-18 animate-surgir items-center justify-center rounded-full bg-teal-50 ring-8 ring-teal-50/60 motion-reduce:animate-none alta:size-24">
                <div className="flex size-12 items-center justify-center rounded-full bg-teal-500 shadow-lg shadow-teal-500/30 alta:size-16">
                  <CircleCheck className="size-7 text-white alta:size-9" strokeWidth={2.25} aria-hidden="true" />
                </div>
              </div>
            )}
            <h1 className="mt-[clamp(1rem,2.5dvh,1.5rem)] font-display text-2xl font-bold text-slate-900 sm:text-3xl">
              {inelegivel ? 'Participação encerrada' : 'Questionário concluído!'}
            </h1>
            <p className="mx-auto mt-2 max-w-xl text-sm text-slate-500 sm:text-base">
              {inelegivel
                ? 'Obrigado pelo interesse. Com base nas suas respostas, sua participação termina aqui.'
                : 'Muito obrigado pelo seu tempo. Suas respostas foram salvas com segurança.'}
            </p>
          </header>

          {!inelegivel && (
          <>
          <hr className="my-[clamp(0.75rem,2.5dvh,1.5rem)] border-slate-200" />

          <section className="mx-auto max-w-xl text-center">
            <h2 className="text-sm font-semibold text-slate-900">
              Por que sua contribuição importa
            </h2>
            {/* Versão curta em telas baixas; a completa quando há altura sobrando */}
            <p className="mt-1 text-sm leading-relaxed text-slate-500 alta:hidden">
              A pesquisa analisa como a IA generativa muda o trabalho de quem programa. O relatório
              final será enviado ao seu e-mail.
            </p>
            <p className="mt-1 hidden text-sm leading-relaxed text-slate-500 alta:block">
              Esta pesquisa analisa empiricamente se a adoção de Inteligência Artificial
              Generativa altera a velocidade e a complexidade na resolução de problemas lógicos de
              programação. O relatório consolidado pós-banca examinadora será compartilhado em seu
              e-mail de cadastro.
            </p>
          </section>
          </>
          )}

          <div className="mt-[clamp(1rem,3dvh,1.5rem)] flex flex-col items-center gap-3">
            {/* Link de texto, no mesmo estilo dos links das outras telas */}
            <button
              type="button"
              onClick={handleVoltarInicio}
              className="group flex items-center gap-1.5 rounded font-semibold text-primary hover:underline focus:outline-none focus-visible:ring-2 focus-visible:ring-primary-300 focus-visible:ring-offset-2"
            >
              Voltar para o início
              <ArrowRight
                className="size-4 transition-transform group-hover:translate-x-0.5"
                aria-hidden="true"
              />
            </button>
            <p className="flex items-center gap-1.5 text-xs text-slate-400">
              <Lock className="size-3.5" aria-hidden="true" />
              Cada conta responde uma única vez.
            </p>
          </div>
        </div>
        </div>
      </main>

      <AppFooter />
    </div>
  )
}

export default Finalizacao
