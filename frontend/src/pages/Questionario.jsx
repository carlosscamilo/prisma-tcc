import { ArrowDown, ArrowRight, Check, HardDrive } from 'lucide-react'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import AlertaErro from '../components/AlertaErro.jsx'
import AppFooter from '../components/AppFooter.jsx'
import AppHeader from '../components/AppHeader.jsx'
import Button from '../components/Button.jsx'
import OverlayCarregando from '../components/OverlayCarregando.jsx'
import JanelaDocumento from '../components/JanelaDocumento.jsx'
import { useAuth } from '../contexts/AuthContext.jsx'
import {
  concluirParticipacao,
  iniciarParticipacao,
  obterColeta,
  obterParticipacao,
  obterQuestionario,
  salvarRespostas,
} from '../services/questionario.js'
import {
  TAMANHO_MAXIMO_TEXTO,
  carregarProgresso,
  limparProgresso,
  montarEnvio,
  nomeFerramenta,
  numeroModulo,
  opcoesDaPergunta,
  perguntasVisiveis,
  prepararQuestionario,
  respostaCompleta,
  respostaEncerra,
  salvarProgresso,
  trocarFerramenta,
} from '../utils/questionario.js'
import { baixarTermo, CODIGO_TERMO, TEXTO_ACEITE } from '../utils/documentos.js'

const LETRAS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

// Enunciados usam **texto** para destaque (ex.: "sua capacidade de programar **sem** ajuda de IA")
function TextoFormatado({ texto }) {
  return texto.split('**').map((parte, i) =>
    i % 2 ? (
      <strong key={i} className="font-bold underline decoration-primary-300 underline-offset-2">
        {parte}
      </strong>
    ) : (
      parte
    ),
  )
}

function Alternativa({ letra, texto, selecionada, multipla, onSelecionar }) {
  return (
    <button
      type="button"
      role={multipla ? 'checkbox' : 'radio'}
      aria-checked={selecionada}
      onClick={onSelecionar}
      className={`flex w-full items-center gap-3 rounded-lg border px-3 py-[clamp(0.375rem,1.4dvh,1.125rem)] text-left text-sm transition sm:gap-4 sm:px-4 alta:text-base focus:outline-none focus:ring-2 focus:ring-primary-300 ${
        selecionada
          ? 'border-primary bg-primary-50 font-semibold text-slate-900'
          : 'border-slate-200 bg-white text-slate-700 hover:border-primary-300 hover:bg-slate-50'
      }`}
    >
      <span
        className={`flex size-6 shrink-0 items-center justify-center border text-xs font-semibold alta:size-7 alta:text-sm ${
          multipla ? 'rounded-md' : 'rounded-full'
        } ${selecionada ? 'border-primary bg-primary text-white' : 'border-slate-300 text-slate-500'}`}
        aria-hidden="true"
      >
        {multipla && selecionada ? <Check className="size-4" strokeWidth={3} /> : letra}
      </span>
      {texto}
    </button>
  )
}

const classeCampoTexto =
  'w-full rounded-lg border border-slate-200 bg-white px-3 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 focus:border-primary focus:outline-none focus:ring-2 focus:ring-primary-100 sm:px-4 alta:text-base'

// "Outra: ____"
function CampoOutra({ valor, onMudar }) {
  return (
    <input
      type="text"
      value={valor ?? ''}
      onChange={(e) => onMudar(e.target.value)}
      maxLength={TAMANHO_MAXIMO_TEXTO}
      placeholder="Qual? Descreva aqui"
      aria-label="Descreva a opção Outra"
      autoFocus
      className={classeCampoTexto}
    />
  )
}

function RespostaOpcoes({ pergunta, opcoes, resposta, onMudar }) {
  const multipla = pergunta.tipo === 'multipla'
  const ids = multipla ? (resposta?.opcoes ?? []) : resposta?.opcao_id != null ? [resposta.opcao_id] : []
  const outraMarcada = pergunta.opcoes_de_id == null && opcoes.some((o) => o.permite_texto && ids.includes(o.id))

  function selecionar(opcao) {
    if (!multipla) {
      onMudar({ ...resposta, opcao_id: opcao.id })
      return
    }
    let novas
    if (ids.includes(opcao.id)) novas = ids.filter((id) => id !== opcao.id)
    else if (opcao.exclusiva) novas = [opcao.id] // "Nenhuma dessas" desmarca as outras
    else novas = [...ids.filter((id) => !opcoes.find((o) => o.id === id)?.exclusiva), opcao.id]
    onMudar({ ...resposta, opcoes: novas })
  }

  return (
    <div
      role={multipla ? 'group' : 'radiogroup'}
      aria-label="Alternativas"
      className="flex flex-col gap-[clamp(0.375rem,1.2dvh,0.875rem)]"
    >
      {opcoes.map((opcao, i) => (
        <Alternativa
          key={opcao.id}
          letra={LETRAS[i]}
          texto={opcao.rotulo}
          multipla={multipla}
          selecionada={ids.includes(opcao.id)}
          onSelecionar={() => selecionar(opcao)}
        />
      ))}
      {outraMarcada && <CampoOutra valor={resposta?.texto} onMudar={(texto) => onMudar({ ...resposta, texto })} />}
    </div>
  )
}

// Vários subitens respondidos com a mesma escala (ex.: 2.4 a–e, bloco 3)
function RespostaMatriz({ pergunta, opcoes, resposta, onMudar }) {
  const itens = resposta?.itens ?? {}

  return (
    <div className="flex flex-col gap-[clamp(0.375rem,1.2dvh,0.75rem)]">
      {pergunta.subitens.map((subitem) => (
        <div
          key={subitem.id}
          role="radiogroup"
          aria-label={subitem.texto}
          className={`rounded-lg border px-3 py-2.5 transition sm:px-4 ${
            itens[subitem.id] != null ? 'border-primary-200 bg-primary-50/40' : 'border-slate-200 bg-white'
          }`}
        >
          <p className="text-sm font-medium text-slate-800 alta:text-base">{subitem.texto}</p>
          <div className="mt-2 flex flex-wrap gap-1.5">
            {opcoes.map((opcao) => {
              const selecionada = itens[subitem.id] === opcao.id
              return (
                <button
                  key={opcao.id}
                  type="button"
                  role="radio"
                  aria-checked={selecionada}
                  onClick={() => onMudar({ itens: { ...itens, [subitem.id]: opcao.id } })}
                  className={`rounded-full border px-3 py-1 text-xs transition focus:outline-none focus:ring-2 focus:ring-primary-300 sm:text-sm ${
                    selecionada
                      ? 'border-primary bg-primary font-semibold text-white'
                      : 'border-slate-200 bg-white text-slate-600 hover:border-primary-300 hover:bg-slate-50'
                  }`}
                >
                  {opcao.rotulo}
                </button>
              )
            })}
          </div>
        </div>
      ))}
    </div>
  )
}

function RespostaAberta({ pergunta, resposta, onMudar }) {
  return (
    <div>
      <textarea
        value={resposta?.texto ?? ''}
        onChange={(e) => onMudar({ texto: e.target.value })}
        maxLength={TAMANHO_MAXIMO_TEXTO}
        rows={6}
        placeholder={pergunta.obrigatoria ? 'Escreva sua resposta' : 'Escreva sua resposta (opcional)'}
        aria-label="Sua resposta"
        className={`${classeCampoTexto} resize-y`}
      />
      {!pergunta.obrigatoria && (
        <p className="mt-1.5 text-xs text-slate-500">Resposta opcional: você pode seguir sem escrever.</p>
      )}
    </div>
  )
}

// Diálogo do TCLE sobre as perguntas. A caixa de aceite só libera depois de rolar o termo até o fim
// e "Seguir" só libera com a caixa marcada. Quem não concorda volta ao início.
function TermoConsentimento({ termo, opcoes, iniciando, erro, onAceitar, onVoltarInicio }) {
  const [marcado, setMarcado] = useState(false)
  const [leuTudo, setLeuTudo] = useState(false)
  const textoRef = useRef(null)

  // Opção gravada como resposta da 0.1. `encerra === false` explícito: se a API não mandar o campo,
  // não há aceite possível (evita gravar "Não concordo" por engano)
  const opcaoAceite = opcoes.find((o) => o.encerra === false)
  const podeSeguir = marcado && leuTudo && opcaoAceite != null

  useEffect(() => {
    const el = textoRef.current
    if (!el) return
    function conferir() {
      if (el.scrollTop + el.clientHeight >= el.scrollHeight - 8) setLeuTudo(true)
    }
    el.addEventListener('scroll', conferir, { passive: true })
    // Também confere ao abrir e ao mudar o tamanho da tela: termo curto, que cabe inteiro, já conta como lido
    const observador = new ResizeObserver(conferir)
    observador.observe(el)
    return () => {
      el.removeEventListener('scroll', conferir)
      observador.disconnect()
    }
  }, [])

  return (
    <JanelaDocumento
      rotulo="Antes de começar"
      titulo={termo.enunciado}
      texto={termo.instrucao}
      dicaBaixar="Baixar o termo"
      onBaixar={() => baixarTermo(termo)}
      textoRef={textoRef}
    >
        <footer className="shrink-0 space-y-3 border-t border-slate-200 bg-slate-50 px-5 py-4 sm:px-6">
          {!leuTudo && (
            <p className="flex items-center gap-1.5 text-xs font-medium text-slate-500">
              <ArrowDown className="size-3.5 animate-bounce motion-reduce:animate-none" aria-hidden="true" />
              Role o termo até o fim para liberar o aceite.
            </p>
          )}

          <label
            className={`flex items-start gap-3 rounded-lg border px-3 py-2.5 text-sm transition ${
              leuTudo ? 'cursor-pointer' : 'cursor-not-allowed opacity-50'
            } ${marcado ? 'border-primary bg-primary-50 font-semibold text-slate-900' : 'border-slate-200 bg-white text-slate-700'}`}
          >
            <input
              type="checkbox"
              checked={marcado}
              disabled={!leuTudo}
              onChange={(e) => setMarcado(e.target.checked)}
              className="mt-0.5 size-4 shrink-0 cursor-pointer accent-primary disabled:cursor-not-allowed"
            />
            {TEXTO_ACEITE}
          </label>

          <AlertaErro>{erro}</AlertaErro>

          <div className="flex flex-col-reverse gap-2 sm:flex-row sm:justify-end">
            {/* Sempre liberado: a pessoa pode desistir por agora e voltar depois */}
            <Button variant="secondary" fullWidth={false} className="sm:mr-auto" onClick={onVoltarInicio}>
              Voltar
            </Button>
            <Button fullWidth={false} onClick={() => onAceitar(opcaoAceite.id)} disabled={!podeSeguir || iniciando}>
              {iniciando ? 'Iniciando...' : 'Seguir'}
            </Button>
          </div>
        </footer>
    </JanelaDocumento>
  )
}

function Moldura({ children }) {
  return (
    <div className="flex h-dvh flex-col bg-slate-50 font-sans">
      <AppHeader />
      {children}
      <div className="hidden sm:block">
        <AppFooter />
      </div>
    </div>
  )
}

function Questionario() {
  const navigate = useNavigate()
  const { usuario } = useAuth()
  const [carga, setCarga] = useState({ estado: 'carregando' }) // carregando | pronto | erro
  const [progresso, setProgresso] = useState(() => carregarProgresso(usuario.id))
  const [enviando, setEnviando] = useState(false)
  const [erroEnvio, setErroEnvio] = useState('')
  // O termo é aceito a cada vez que a tela abre: um aceite antigo guardado no navegador não vale
  const [termoAceitoAgora, setTermoAceitoAgora] = useState(false)
  const [iniciando, setIniciando] = useState(false)
  const [erroTermo, setErroTermo] = useState('')
  const cardRef = useRef(null)

  const carregar = useCallback(() => {
    let ativo = true
    // Só consulta a situação: o início é marcado ao aceitar o termo (ver aceitarTermo)
    Promise.all([obterQuestionario(), obterParticipacao(), obterColeta()])
      .then(([questionario, participacao, coleta]) => {
        if (!ativo) return
        // Já participou, ou a coleta acabou: a tela de início mostra a situação
        if (participacao.status === 'encerrada' || coleta.encerrada) {
          limparProgresso(usuario.id)
          navigate('/inicio', { replace: true })
          return
        }
        setCarga({
          estado: 'pronto',
          q: prepararQuestionario(questionario),
          ordemAleatoria: participacao.ordem_aleatoria, // null até iniciar
        })
      })
      .catch((erro) => {
        if (!ativo) return
        setCarga({ estado: 'erro', mensagem: erro.message })
      })
    return () => {
      ativo = false
    }
  }, [navigate, usuario.id])

  useEffect(() => carregar(), [carregar])

  useEffect(() => {
    salvarProgresso(usuario.id, progresso)
  }, [usuario.id, progresso])

  const { q, ordemAleatoria } = carga
  const { respostas, atualId } = progresso

  const visiveis = useMemo(
    () => (q ? perguntasVisiveis(q, ordemAleatoria, respostas) : []),
    [q, ordemAleatoria, respostas],
  )
  const termo = q?.porCodigo.get(CODIGO_TERMO)
  // Sequência navegável: tudo menos o termo, que fica no diálogo
  const etapas = useMemo(() => visiveis.filter((p) => p !== termo), [visiveis, termo])
  const indiceSalvo = etapas.findIndex((p) => p.id === atualId)
  const atual = indiceSalvo === -1 ? 0 : indiceSalvo
  const pergunta = etapas[atual]

  // Cada pergunta nova começa do topo do card
  useEffect(() => {
    cardRef.current?.scrollTo({ top: 0 })
  }, [pergunta?.id])

  if (carga.estado !== 'pronto' || !pergunta) {
    return (
      <Moldura>
        <main className="relative mx-auto flex min-h-0 w-full max-w-3xl flex-1 flex-col justify-center gap-4 px-4 sm:px-6">
          {carga.estado === 'erro' ? (
            <>
              <AlertaErro>{carga.mensagem}</AlertaErro>
              <Button fullWidth={false} className="self-start" onClick={() => {
                setCarga({ estado: 'carregando' })
                carregar()
              }}>
                Tentar novamente
              </Button>
            </>
          ) : (
            <OverlayCarregando mensagem="Carregando questionário..." />
          )}
        </main>
      </Moldura>
    )
  }

  const termoAceito =
    !termo || (termoAceitoAgora && respostaCompleta(q, termo, respostas) && !respostaEncerra(q, termo, respostas))
  const total = etapas.length
  const completa = respostaCompleta(q, pergunta, respostas)
  const encerra = completa && respostaEncerra(q, pergunta, respostas)
  const ehPrimeira = atual === 0
  const ehUltima = atual === total - 1
  const porcentagem = ((atual + 1) / total) * 100
  const indiceModulo = q.indiceModulo.get(pergunta.modulo_id) ?? 0
  const modulo = q.modulos[indiceModulo]
  const ferramenta = nomeFerramenta(q, respostas)
  const opcoes = opcoesDaPergunta(q, pergunta, respostas)

  function irPara(indice) {
    setErroEnvio('')
    setProgresso((p) => ({ ...p, atualId: etapas[indice].id }))
  }

  function mudarResposta(resposta) {
    setErroEnvio('')
    setProgresso((p) => ({ ...p, atualId: pergunta.id, respostas: { ...p.respostas, [pergunta.id]: resposta } }))
  }

  // Envia tudo de uma vez. Com `encerrando`, só até a pergunta atual (TCLE recusado ou filtro).
  async function enviar(perguntas, respostasEnvio, encerrando) {
    const faltando = perguntas.find((p) => !respostaCompleta(q, p, respostasEnvio))
    if (faltando) {
      if (faltando !== termo) irPara(etapas.indexOf(faltando)) // sem o termo, o diálogo já está aberto
      return
    }

    setEnviando(true)
    setErroEnvio('')
    try {
      let participacao = await salvarRespostas(montarEnvio(q, perguntas, respostasEnvio))
      if (!encerrando && participacao.status === 'em_andamento') participacao = await concluirParticipacao()
      limparProgresso(usuario.id)
      navigate('/concluido', { replace: true, state: { status: participacao.status } })
    } catch (erro) {
      if (erro.status === 409 || erro.status === 403) {
        // Participação já encerrada (ex.: em outra aba) ou coleta encerrada (403): a tela de início mostra a situação
        navigate('/inicio', { replace: true })
        return
      }
      setErroEnvio(erro.message)
      setEnviando(false)
    }
  }

  function avancar() {
    if (!completa || enviando) return
    if (encerra) enviar(visiveis.slice(0, visiveis.indexOf(pergunta) + 1), respostas, true)
    else if (ehUltima) enviar(visiveis, respostas, false)
    else irPara(atual + 1)
  }

  // O aceite marca o início da participação (tempo de resposta) e sorteia a ordem dos grupos.
  // /iniciar não reinicia uma participação já começada: vale a hora do primeiro aceite.
  async function aceitarTermo(opcaoId) {
    setIniciando(true)
    setErroTermo('')
    try {
      const participacao = await iniciarParticipacao()
      setCarga((c) => ({ ...c, ordemAleatoria: participacao.ordem_aleatoria }))
      setErroEnvio('')
      setTermoAceitoAgora(true)
      setProgresso((p) => ({ ...p, respostas: { ...p.respostas, [termo.id]: { opcao_id: opcaoId } } }))
    } catch (erro) {
      // 409 = já participou (ex.: concluiu em outra aba); 403 = coleta encerrada
      if (erro.status === 409 || erro.status === 403) {
        limparProgresso(usuario.id)
        navigate('/inicio', { replace: true })
        return
      }
      setErroTermo(erro.message)
    } finally {
      setIniciando(false)
    }
  }

  return (
    // Altura exata da tela: o card da pergunta cresce ou encolhe para ocupar o espaço
    // entre o cabeçalho e os botões, sem scroll na página
    <Moldura>
      {/* Com o termo aberto, as perguntas ficam ao fundo sem receber cliques nem foco */}
      <main
        inert={!termoAceito}
        className="animate-entrar relative mx-auto flex min-h-0 w-full max-w-3xl flex-1 flex-col justify-center px-4 py-[clamp(0.75rem,2.5dvh,2.5rem)] sm:px-6">
        {enviando && termoAceito && <OverlayCarregando mensagem="Enviando suas respostas..." />}

        {/* O scroll interno só aparece se a tela for baixa demais para a pergunta */}
        <section
          ref={cardRef}
          className="flex min-h-0 max-h-[38rem] flex-1 flex-col overflow-y-auto rounded-xl border border-slate-200 bg-white p-[clamp(0.875rem,2.5dvh,2rem)]"
        >
          {/* Progresso dentro do card, junto da pergunta, em vez de textos soltos acima */}
          <div className="flex items-center justify-between gap-3">
            <p className="text-xs font-semibold uppercase tracking-wide text-primary">
              Módulo {numeroModulo(indiceModulo)}
              {/* No celular só o número, para o rótulo caber em uma linha */}
              {modulo && <span className="hidden sm:inline">: {modulo.titulo}</span>}
            </p>
            <p className="shrink-0 text-sm font-medium tabular-nums text-slate-500">
              {atual + 1} de {total}
            </p>
          </div>

          <div
            className="mt-3 h-1.5 w-full shrink-0 overflow-hidden rounded-full bg-slate-100"
            role="progressbar"
            aria-valuemin={1}
            aria-valuemax={total}
            aria-valuenow={atual + 1}
            aria-label="Progresso do questionário"
          >
            <div
              className="h-full rounded-full bg-primary transition-[width] duration-500 ease-out"
              style={{ width: `${porcentagem}%` }}
            />
          </div>

          {/* Pergunta e alternativas ficam centralizadas no espaço que sobra no card */}
          <div key={pergunta.id} className="my-auto pt-[clamp(0.5rem,2dvh,2rem)]">
            <h1 className="text-base font-semibold leading-snug text-slate-900 sm:text-lg alta:text-xl">
              <TextoFormatado texto={trocarFerramenta(pergunta.enunciado, ferramenta)} />
            </h1>

            {pergunta.instrucao && (
              <p className="mt-[clamp(0.375rem,1dvh,0.75rem)] whitespace-pre-line text-sm text-slate-500">
                {trocarFerramenta(pergunta.instrucao, ferramenta)}
              </p>
            )}

            <div className="mt-[clamp(0.75rem,2.5dvh,1.5rem)]">
              {pergunta.tipo === 'matriz' ? (
                <RespostaMatriz
                  pergunta={pergunta}
                  opcoes={opcoes}
                  resposta={respostas[pergunta.id]}
                  onMudar={mudarResposta}
                />
              ) : pergunta.tipo === 'aberta' ? (
                <RespostaAberta pergunta={pergunta} resposta={respostas[pergunta.id]} onMudar={mudarResposta} />
              ) : (
                <RespostaOpcoes
                  pergunta={pergunta}
                  opcoes={opcoes}
                  resposta={respostas[pergunta.id]}
                  onMudar={mudarResposta}
                />
              )}
            </div>
          </div>
        </section>

        {erroEnvio && (
          <div className="mt-3 shrink-0">
            <AlertaErro>{erroEnvio}</AlertaErro>
          </div>
        )}

        <nav className="mt-[clamp(0.75rem,2.5dvh,1.5rem)] flex shrink-0 items-center justify-between gap-4">
          {/* Botões com a mesma largura fixa para o contador ficar sempre no centro */}
          <Button
            variant="secondary"
            fullWidth={false}
            className="w-36 shrink-0"
            onClick={() => irPara(atual - 1)}
            disabled={ehPrimeira || enviando}
          >
            Voltar
          </Button>
          {/* As respostas só vão para o servidor ao finalizar */}
          <p className="hidden flex-1 items-center justify-center gap-1.5 text-center text-xs text-slate-500 sm:flex">
            <HardDrive className="size-4 shrink-0 text-teal-600" aria-hidden="true" />
            Progresso salvo neste navegador até você finalizar
          </p>
          <Button fullWidth={false} className="w-36 shrink-0" onClick={avancar} disabled={!completa || enviando}>
            <span className="flex items-center justify-center gap-2">
              {ehUltima ? 'Finalizar' : encerra ? 'Encerrar' : 'Próxima'}
              <ArrowRight className="size-4" aria-hidden="true" />
            </span>
          </Button>
        </nav>
      </main>

      {!termoAceito && (
        <TermoConsentimento
          termo={termo}
          opcoes={opcoesDaPergunta(q, termo, respostas)}
          iniciando={iniciando}
          erro={erroTermo}
          onAceitar={aceitarTermo}
          onVoltarInicio={() => navigate('/inicio')}
        />
      )}
    </Moldura>
  )
}

export default Questionario
