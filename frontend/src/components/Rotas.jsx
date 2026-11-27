import { Pyramid } from 'lucide-react'
import { Navigate, useLocation } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext.jsx'

// Enquanto confere a sessão salva ao abrir o site. Aparece com atraso para não piscar
// quando a conferência é rápida.
function TelaCarregando() {
  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-50" role="status" aria-label="Carregando">
      <div className="flex animate-aparecer-com-atraso flex-col items-center gap-3">
        <Pyramid className="size-10 animate-respirar text-primary" strokeWidth={2.25} aria-hidden="true" />
        <span className="text-sm font-semibold tracking-wide text-slate-500">Prisma</span>
      </div>
    </div>
  )
}

// Só para quem está logado; senão, manda para o login lembrando de onde veio
export function RotaPrivada({ children }) {
  const { sessao, validando, saidaVoluntaria } = useAuth()
  const location = useLocation()

  if (validando) return <TelaCarregando />
  // Quem clicou em "Sair" volta pelo início ao entrar de novo; quem teve a sessão expirada volta aqui
  if (!sessao) return <Navigate to="/login" replace state={saidaVoluntaria ? null : { from: location.pathname }} />
  return children
}

// Login e cadastro: quem já está logado segue direto para a aplicação
export function RotaPublica({ children }) {
  const { sessao, validando } = useAuth()
  const location = useLocation()

  if (validando) return <TelaCarregando />
  if (sessao) return <Navigate to={location.state?.from ?? '/inicio'} replace />
  return children
}
