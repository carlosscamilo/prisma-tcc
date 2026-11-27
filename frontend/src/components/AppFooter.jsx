import { Pyramid } from 'lucide-react'
import { useCallback, useState } from 'react'
import { obterQuestionario } from '../services/questionario.js'
import { POLITICA_PRIVACIDADE, TITULO_POLITICA } from '../conteudo/politicaPrivacidade.js'
import { baixarPolitica, baixarTermo, CODIGO_TERMO } from '../utils/documentos.js'
import JanelaDocumento from './JanelaDocumento.jsx'

const EMAIL_PESQUISADOR = 'carlos_camilo250@hotmail.com'

const classeLink = 'hover:text-primary hover:underline focus:outline-none focus-visible:text-primary focus-visible:underline'

// O texto do termo vem da API (pergunta 0.1); fica guardado depois da primeira leitura
let termoEmCache = null
async function carregarTermo() {
  if (!termoEmCache) {
    const questionario = await obterQuestionario()
    termoEmCache = questionario.perguntas.find((p) => p.codigo === CODIGO_TERMO) ?? null
  }
  if (!termoEmCache) throw new Error('Termo não encontrado.')
  return termoEmCache
}

const TERMO_INDISPONIVEL = {
  enunciado: 'Termo de Consentimento',
  instrucao: 'Não foi possível carregar o termo agora. Tente de novo em instantes.',
}

function Rotulo({ texto, curto }) {
  return (
    <>
      <span className="lg:hidden">{curto}</span>
      <span className="hidden lg:inline">{texto}</span>
    </>
  )
}

function AppFooter() {
  // null (fechado) | { tipo: 'termo', termo, erro } | { tipo: 'privacidade' }
  const [janela, setJanela] = useState(null)
  const [abrindo, setAbrindo] = useState(false)
  const fechar = useCallback(() => setJanela(null), [])

  async function abrirTermo() {
    setAbrindo(true)
    try {
      setJanela({ tipo: 'termo', termo: await carregarTermo() })
    } catch {
      setJanela({ tipo: 'termo', termo: TERMO_INDISPONIVEL, erro: true })
    } finally {
      setAbrindo(false)
    }
  }

  return (
    <footer className="border-t border-slate-200 bg-white">
      {/* No celular e no tablet cabe em uma linha só, para sobrar altura para o conteúdo */}
      <div className="mx-auto flex max-w-page items-center justify-between gap-4 px-4 py-3 text-xs text-slate-500 sm:px-6 lg:py-5 lg:text-sm lg:px-10">
        <div className="flex items-center gap-x-3">
          <span className="flex items-center gap-1.5 font-display font-semibold text-slate-900">
            <Pyramid className="size-5 text-primary" strokeWidth={2.25} aria-hidden="true" />
            Prisma
          </span>
          <span className="hidden text-slate-300 lg:inline" aria-hidden="true">·</span>
          <p className="hidden lg:block">
            © {new Date().getFullYear()} Pesquisa Acadêmica. Todos os direitos reservados.
          </p>
        </div>
        <nav className="flex gap-x-4 font-medium text-slate-600 lg:gap-x-6">
          <button type="button" onClick={abrirTermo} disabled={abrindo} className={`${classeLink} disabled:cursor-wait`}>
            <Rotulo texto="Termos de Uso" curto="Termos" />
          </button>
          <button type="button" onClick={() => setJanela({ tipo: 'privacidade' })} className={classeLink}>
            <Rotulo texto="Privacidade" curto="Privacidade" />
          </button>
          <a href={`mailto:${EMAIL_PESQUISADOR}`} title={EMAIL_PESQUISADOR} className={classeLink}>
            <Rotulo texto="Contato do Pesquisador" curto="Contato" />
          </a>
        </nav>
      </div>

      {janela?.tipo === 'termo' && (
        <JanelaDocumento
          rotulo="Termos de Uso"
          titulo={janela.termo.enunciado}
          texto={janela.termo.instrucao}
          dicaBaixar="Baixar o termo"
          onBaixar={janela.erro ? null : () => baixarTermo(janela.termo)}
          onFechar={fechar}
        />
      )}
      {janela?.tipo === 'privacidade' && (
        <JanelaDocumento
          rotulo="Privacidade"
          titulo={TITULO_POLITICA}
          texto={POLITICA_PRIVACIDADE}
          dicaBaixar="Baixar a política"
          onBaixar={baixarPolitica}
          onFechar={fechar}
        />
      )}
    </footer>
  )
}

export default AppFooter
