import { Pyramid } from 'lucide-react'

// Véu sobre a área que está esperando a API (ex.: formulário de login).
// O elemento pai precisa ter `relative`. Só fica visível se a espera passar de 150 ms.
function OverlayCarregando({ mensagem = 'Carregando...' }) {
  return (
    <div
      role="status"
      aria-live="polite"
      className="absolute inset-0 z-20 flex animate-aparecer-com-atraso flex-col items-center justify-center gap-4 rounded-2xl bg-white/85 backdrop-blur-[2px]"
    >
      <div className="relative flex size-14 items-center justify-center">
        {/* anel girando em volta do logo */}
        <span className="absolute inset-0 animate-spin rounded-full border-[3px] border-primary-100 border-t-primary motion-reduce:animate-none" />
        <Pyramid className="size-6 text-primary" strokeWidth={2.25} aria-hidden="true" />
      </div>
      <p className="text-sm font-medium text-slate-600">{mensagem}</p>
    </div>
  )
}

export default OverlayCarregando
