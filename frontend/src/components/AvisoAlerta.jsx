import { AlertTriangle } from 'lucide-react'

function AvisoAlerta({ titulo, children, className = '' }) {
  return (
    <div className={`flex gap-3 rounded-xl border border-amber-200 bg-amber-50 p-4 ${className}`}>
      <AlertTriangle className="size-5 shrink-0 text-amber-600" aria-hidden="true" />
      <div>
        <p className="font-semibold text-amber-700">{titulo}</p>
        <p className="mt-1 text-sm text-slate-700">{children}</p>
      </div>
    </div>
  )
}

export default AvisoAlerta
