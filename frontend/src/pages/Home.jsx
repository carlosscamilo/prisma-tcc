import { AlertCircle, Clock, Lock } from 'lucide-react'
import { useCallback, useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import AlertaErro from '../components/AlertaErro.jsx'
import AppFooter from '../components/AppFooter.jsx'
import AppHeader from '../components/AppHeader.jsx'
import Button from '../components/Button.jsx'
import OverlayCarregando from '../components/OverlayCarregando.jsx'
import { useAuth } from '../contexts/AuthContext.jsx'
import { obterColeta, obterParticipacao, obterQuestionario } from '../services/questionario.js'
import { limparProgresso, numeroModulo, prepararQuestionario } from '../utils/questionario.js'

const avisos = [
  {
    icone: Lock,
    curto: 'Anônimo',
    titulo: 'Privacidade Garantida',
    descricao: 'Respostas anônimas, analisadas apenas em conjunto.',
  },
  {
    icone: Clock,
    curto: '10 minutos',
    titulo: 'Tempo Estimado: 10 minutos',
    descricao: 'Questões objetivas sobre a sua experiência.',
  },
  {
    icone: AlertCircle,
    curto: 'Resposta única',
    titulo: 'Resposta Única',
    descricao: 'Cada conta responde ao questionário uma única vez.',
  },
]

// Espaço vertical que acompanha a altura da tela: menor em telas baixas, maior nas altas
const ESPACO = 'gap-[clamp(0.75rem,2dvh,2rem)]'

function BoasVindas({ primeiroNome, modulos, emAndamento, onComecar }) {
  return (
    <div className={`flex flex-col ${ESPACO}`}>
      <div>
        <h1 className="font-display text-2xl font-bold text-slate-900 sm:text-3xl">
          Olá, {primeiroNome}! Boas-vindas à pesquisa.
        </h1>
        <p className="mt-2 text-sm leading-relaxed text-slate-600 sm:hidden">
          A parte prática do meu TCC: como a IA está mudando o trabalho de quem programa.
        </p>
        <p className="mt-2 hidden leading-relaxed text-slate-600 sm:block">
          Este questionário é a parte prática do meu Trabalho de Conclusão de Curso (TCC) e
          analisa como a IA está mudando a rotina de quem desenvolve software.
        </p>
      </div>

      {/* No desktop os dois cards ficam lado a lado (2/5 e 3/5), com o mesmo topo e a mesma
          altura, e o botão vai para a linha de baixo */}
      <div className={`grid lg:grid-cols-5 ${ESPACO} lg:gap-8`}>
        {/* No celular os avisos viram três blocos curtos lado a lado */}
        <ul className="grid grid-cols-3 gap-2 sm:hidden">
          {avisos.map(({ icone: Icone, curto }) => (
            <li
              key={curto}
              className="flex flex-col items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-2 py-3 text-center"
            >
              <div className="flex size-8 items-center justify-center rounded-lg bg-primary-50">
                <Icone className="size-4 text-primary" aria-hidden="true" />
              </div>
              <p className="text-xs font-semibold text-slate-900">{curto}</p>
            </li>
          ))}
        </ul>

        <div className="hidden flex-col rounded-xl border border-slate-200 bg-white p-6 sm:flex lg:col-span-2 lg:row-start-1">
          <h2 className="font-bold text-slate-900">Importante saber antes de iniciar:</h2>
          {/* Três faixas iguais, separadas por linhas, ocupando a mesma altura do card de estrutura */}
          <ul className="mt-2 flex flex-1 flex-col divide-y divide-slate-100 alta:mt-3">
            {avisos.map(({ icone: Icone, titulo, descricao }) => (
              <li key={titulo} className="flex flex-1 items-center gap-4 py-3">
                <div className="flex size-8 shrink-0 items-center justify-center rounded-lg bg-primary-50 alta:size-10">
                  <Icone className="size-4 text-primary alta:size-5" aria-hidden="true" />
                </div>
                <div>
                  <p className="font-bold text-slate-900">{titulo}</p>
                  <p className="mt-0.5 hidden text-sm text-slate-500 lg:block">{descricao}</p>
                </div>
              </li>
            ))}
          </ul>
        </div>

        <button
          type="button"
          onClick={onComecar}
          className="w-full rounded-lg bg-primary px-8 py-3 font-semibold text-white transition hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-300 focus:ring-offset-2 sm:w-auto sm:justify-self-start lg:col-span-5 lg:row-start-2"
        >
          {emAndamento ? 'Continuar questionário' : 'Começar questionário'}
        </button>

        <aside className="flex flex-col rounded-xl border border-slate-200 bg-white px-4 py-3.5 sm:p-6 lg:col-span-3 lg:col-start-3 lg:row-start-1">
          <h2 className="font-bold text-slate-900">Estrutura da Pesquisa</h2>
          {/* 8 módulos em duas colunas (4 linhas) em todas as larguras */}
          <ol className="mt-2.5 grid grid-cols-2 gap-x-3 gap-y-1.5 sm:mt-3 sm:gap-3 lg:flex-1 lg:content-around lg:gap-x-6 alta:mt-5 alta:gap-y-5">
            {modulos.map(({ id, titulo, descricao }, index) => (
              <li key={id} className="flex items-baseline gap-2 sm:gap-4">
                <span className="text-lg font-bold leading-none tabular-nums text-primary sm:text-2xl">
                  {numeroModulo(index)}
                </span>
                <div>
                  <p className="text-sm font-bold leading-snug text-slate-900 sm:text-base">{titulo}</p>
                  {/* Descrições dos módulos só no desktop alto: no celular a coluna é estreita demais */}
                  <p className="mt-0.5 hidden text-sm text-slate-500 lg:alta:block">{descricao}</p>
                </div>
              </li>
            ))}
          </ol>
        </aside>
      </div>
    </div>
  )
}

const proximosPassos = [
  {
    titulo: 'Consolidação dos dados',
    descricao: 'Todas as respostas serão tratadas pelo software de análise estatística.',
  },
  {
    titulo: 'Divulgação do TCC por e-mail',
    descricao:
      'O resultado final da pesquisa será divulgado em breve e enviado por e-mail para todos os participantes.',
  },
]

// Depois de responder: o agradecimento e o que acontece a seguir, direto na tela (sem card)
function PesquisaRespondida({ primeiroNome }) {
  return (
    <section className="mx-auto max-w-2xl">
      <h1 className="font-display text-2xl font-bold text-slate-900 sm:text-3xl">
        Obrigado pela sua participação, {primeiroNome}!
      </h1>
      <p className="mt-3 leading-relaxed text-slate-600">
        Suas respostas foram registradas e vão ajudar a entender como a IA está mudando o
        trabalho de quem desenvolve software.
      </p>

      <hr className="my-[clamp(1rem,3dvh,2rem)] border-slate-200" />

      <h2 className="font-bold text-slate-900">Próximos passos</h2>
      <ol className="mt-4 space-y-4 alta:space-y-5">
        {proximosPassos.map(({ titulo, descricao }, index) => (
          <li key={titulo} className="flex gap-3">
            <span className="flex size-6 shrink-0 items-center justify-center rounded-full bg-primary-50 text-xs font-bold text-primary">
              {index + 1}
            </span>
            <div>
              <p className="text-sm font-bold text-slate-900 sm:text-base">{titulo}</p>
              <p className="mt-0.5 text-sm leading-relaxed text-slate-500">{descricao}</p>
            </div>
          </li>
        ))}
      </ol>
    </section>
  )
}

// Fim da coleta, para quem não chegou a concluir: mesmo formato da tela de agradecimento
function ColetaEncerrada({ primeiroNome }) {
  return (
    <section className="mx-auto max-w-2xl">
      <h1 className="font-display text-2xl font-bold text-slate-900 sm:text-3xl">
        Olá, {primeiroNome}! A coleta foi encerrada.
      </h1>
      <p className="mt-3 leading-relaxed text-slate-600">
        A pesquisa não está mais recebendo respostas. Obrigado pelo interesse em participar!
      </p>
      <p className="mt-3 leading-relaxed text-slate-600">
        Respostas que ficaram pela metade não foram enviadas e não entram na análise.
      </p>
    </section>
  )
}

function Home() {
  const { usuario } = useAuth()
  const primeiroNome = usuario.nome.trim().split(/\s+/)[0]
  const navigate = useNavigate()
  // carregando | erro | respondida | coletaEncerrada | pronto
  const [tela, setTela] = useState({ estado: 'carregando' })

  const carregar = useCallback(() => {
    let ativo = true
    Promise.all([obterParticipacao(), obterQuestionario(), obterColeta()])
      .then(([participacao, questionario, coleta]) => {
        if (!ativo) return
        if (participacao.status === 'encerrada' || coleta.encerrada) {
          // Já participou (não pode responder de novo) ou a coleta acabou: descarta qualquer
          // rascunho que tenha sobrado
          limparProgresso(usuario.id)
          setTela({ estado: participacao.status === 'encerrada' ? 'respondida' : 'coletaEncerrada' })
          return
        }
        setTela({
          estado: 'pronto',
          emAndamento: participacao.status === 'em_andamento',
          modulos: prepararQuestionario(questionario).modulos,
        })
      })
      .catch((erro) => {
        if (ativo) setTela({ estado: 'erro', mensagem: erro.message })
      })
    return () => {
      ativo = false
    }
  }, [usuario.id])

  useEffect(() => carregar(), [carregar])

  function handleComecar() {
    navigate('/questionario')
  }

  return (
    // Altura exata da tela: o conteúdo se ajusta para caber sem scroll
    // (o scroll do <main> só aparece se a tela for baixa demais)
    <div className="flex h-dvh flex-col bg-slate-50 font-sans">
      <AppHeader />

      <main className="relative flex min-h-0 flex-1 flex-col overflow-y-auto">
        {tela.estado === 'carregando' && <OverlayCarregando />}

        {tela.estado === 'erro' && (
          <div className="mx-auto my-auto flex w-full max-w-xl flex-col gap-4 px-4">
            <AlertaErro>{tela.mensagem}</AlertaErro>
            <Button fullWidth={false} className="self-start" onClick={() => {
                setTela({ estado: 'carregando' })
                carregar()
              }}>
              Tentar novamente
            </Button>
          </div>
        )}

        {['respondida', 'coletaEncerrada', 'pronto'].includes(tela.estado) && (
          <div className="animate-entrar mx-auto my-auto w-full max-w-page px-4 py-[clamp(1rem,2.5dvh,2.5rem)] sm:px-6 lg:px-10">
            {tela.estado === 'respondida' ? (
              <PesquisaRespondida primeiroNome={primeiroNome} />
            ) : tela.estado === 'coletaEncerrada' ? (
              <ColetaEncerrada primeiroNome={primeiroNome} />
            ) : (
              <BoasVindas
                primeiroNome={primeiroNome}
                modulos={tela.modulos}
                emAndamento={tela.emAndamento}
                onComecar={handleComecar}
              />
            )}
          </div>
        )}
      </main>

      <AppFooter />
    </div>
  )
}

export default Home
