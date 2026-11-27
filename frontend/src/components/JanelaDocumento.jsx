import { Download, X } from 'lucide-react'
import { useEffect, useRef } from 'react'

// Texto do documento: blocos separados por linha em branco; "## " no começo vira subtítulo e
// linhas que começam com "- " viram lista
function Bloco({ linhas }) {
  const grupos = []
  for (const linha of linhas) {
    const item = linha.startsWith('- ')
    const ultimo = grupos.at(-1)
    if (ultimo && ultimo.lista === item) ultimo.linhas.push(item ? linha.slice(2) : linha)
    else grupos.push({ lista: item, linhas: [item ? linha.slice(2) : linha] })
  }
  return grupos.map((g, i) =>
    g.lista ? (
      <ul key={i} className="list-disc space-y-1 pl-5 marker:text-slate-400">
        {g.linhas.map((l, j) => (
          <li key={j}>{l}</li>
        ))}
      </ul>
    ) : (
      <p key={i} className="whitespace-pre-line">
        {g.linhas.join('\n')}
      </p>
    ),
  )
}

function TextoDocumento({ texto }) {
  return (texto ?? '').split(/\n\s*\n/).map((bloco, i) => {
    const [primeira, ...resto] = bloco.trim().split('\n')
    if (!primeira.startsWith('## ')) {
      return (
        <div key={i} className="space-y-1">
          <Bloco linhas={[primeira, ...resto]} />
        </div>
      )
    }
    return (
      <div key={i} className="space-y-1">
        <h3 className="pt-1 font-semibold text-slate-900">{primeira.slice(3)}</h3>
        <Bloco linhas={resto} />
      </div>
    )
  })
}

const classeIcone =
  'flex size-9 items-center justify-center rounded-lg text-slate-500 transition hover:bg-slate-100 hover:text-primary focus:outline-none focus-visible:ring-2 focus-visible:ring-primary-300'

const classeDica =
  'pointer-events-none absolute right-0 top-full z-10 mt-1.5 whitespace-nowrap rounded-md bg-slate-900 px-2 py-1 text-xs font-medium text-white opacity-0 shadow transition-opacity group-hover:opacity-100 group-has-[:focus-visible]:opacity-100'

// Botão só com ícone e dica ao passar o mouse (ou ao focar pelo teclado)
function BotaoIcone({ icone: Icone, dica, onClick }) {
  return (
    <div className="group relative shrink-0">
      <button type="button" onClick={onClick} aria-label={dica} className={classeIcone}>
        <Icone className="size-5" aria-hidden="true" />
      </button>
      <span role="tooltip" className={classeDica}>
        {dica}
      </span>
    </div>
  )
}

// Janela de documento (termo, política): cabeçalho com download, texto com rolagem e um rodapé
// opcional. Com `onFechar`, ganha o botão de fechar e fecha com Esc ou clicando fora.
function JanelaDocumento({ rotulo, titulo, texto, dicaBaixar, onBaixar, textoRef, onFechar, children }) {
  const dialogoRef = useRef(null)

  useEffect(() => {
    dialogoRef.current?.focus()
    if (!onFechar) return
    function teclar(e) {
      if (e.key === 'Escape') onFechar()
    }
    document.addEventListener('keydown', teclar)
    return () => document.removeEventListener('keydown', teclar)
  }, [onFechar])

  return (
    <div
      className="fixed inset-0 z-30 flex animate-aparecer-com-atraso items-center justify-center bg-slate-900/40 p-4 backdrop-blur-sm [animation-delay:0s]"
      onClick={onFechar ? (e) => e.target === e.currentTarget && onFechar() : undefined}
    >
      <div
        ref={dialogoRef}
        role="dialog"
        aria-modal="true"
        aria-labelledby="documento-titulo"
        tabIndex={-1}
        className="flex max-h-[min(42rem,calc(100dvh-2rem))] w-full max-w-2xl flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-xl focus:outline-none"
      >
        <header className="flex shrink-0 items-start justify-between gap-3 border-b border-slate-200 px-5 py-4 sm:px-6">
          <div>
            <p className="text-xs font-semibold uppercase tracking-wide text-primary">{rotulo}</p>
            <h2 id="documento-titulo" className="mt-1 font-display text-lg font-bold text-slate-900 sm:text-xl">
              {titulo}
            </h2>
          </div>
          <div className="flex shrink-0 items-center gap-1">
            {/* Sempre liberado: a pessoa pode guardar uma cópia a qualquer momento */}
            {onBaixar && <BotaoIcone icone={Download} dica={dicaBaixar} onClick={onBaixar} />}
            {onFechar && <BotaoIcone icone={X} dica="Fechar" onClick={onFechar} />}
          </div>
        </header>

        <div
          ref={textoRef}
          tabIndex={0}
          aria-label={`Texto: ${titulo}`}
          className="min-h-0 flex-1 space-y-3 overflow-y-auto px-5 py-4 text-sm leading-relaxed text-slate-700 focus:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-primary-300 sm:px-6 alta:text-base"
        >
          <TextoDocumento texto={texto} />
        </div>

        {children}
      </div>
    </div>
  )
}

export default JanelaDocumento
