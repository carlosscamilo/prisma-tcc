import { ChevronDown, LogOut, Pyramid } from 'lucide-react'
import { useEffect, useRef, useState } from 'react'
import { useAuth } from '../contexts/AuthContext.jsx'

function UserMenu() {
  const [aberto, setAberto] = useState(false)
  const menuRef = useRef(null)
  const { usuario, sair } = useAuth()
  const nomeUsuario = usuario?.nome ?? ''
  const inicial = nomeUsuario.trim().charAt(0).toUpperCase()

  useEffect(() => {
    if (!aberto) return

    function handleClickFora(event) {
      if (!menuRef.current?.contains(event.target)) setAberto(false)
    }
    function handleEsc(event) {
      if (event.key === 'Escape') setAberto(false)
    }

    document.addEventListener('mousedown', handleClickFora)
    document.addEventListener('keydown', handleEsc)
    return () => {
      document.removeEventListener('mousedown', handleClickFora)
      document.removeEventListener('keydown', handleEsc)
    }
  }, [aberto])

  function handleSair() {
    // Saída voluntária: a RotaPrivada manda para o login sem lembrar a tela atual,
    // então ao entrar de novo a pessoa começa pelo início
    sair({ voluntaria: true })
  }

  return (
    <div ref={menuRef} className="relative">
      <button
        type="button"
        onClick={() => setAberto((v) => !v)}
        aria-haspopup="menu"
        aria-expanded={aberto}
        className="flex items-center gap-3 rounded-lg p-1 text-left transition hover:bg-slate-100 focus:outline-none focus:ring-2 focus:ring-primary-300"
      >
        <div
          className="flex size-9 items-center justify-center rounded-full bg-slate-200 text-sm font-bold text-slate-600"
          aria-hidden="true"
        >
          {inicial}
        </div>
        <div className="hidden sm:block">
          <p className="text-sm font-bold leading-tight text-slate-900">{nomeUsuario}</p>
          <p className="text-xs text-slate-500">Participante</p>
        </div>
        <ChevronDown
          className={`size-4 text-slate-400 transition-transform ${aberto ? 'rotate-180' : ''}`}
          aria-hidden="true"
        />
        <span className="sr-only">Abrir menu do usuário</span>
      </button>

      {aberto && (
        <div
          role="menu"
          className="absolute right-0 z-10 mt-2 w-48 overflow-hidden rounded-lg border border-slate-200 bg-white py-1 shadow-lg"
        >
          <button
            type="button"
            role="menuitem"
            onClick={handleSair}
            className="flex w-full items-center gap-2 px-4 py-2.5 text-sm font-medium text-red-600 hover:bg-red-50"
          >
            <LogOut className="size-4" aria-hidden="true" />
            Sair
          </button>
        </div>
      )}
    </div>
  )
}

function AppHeader() {
  return (
    <header className="border-b border-slate-200 bg-white">
      <div className="mx-auto flex max-w-page items-center justify-between gap-4 px-4 py-2.5 sm:px-6 sm:py-4 lg:px-10">
        <div className="flex select-none items-center gap-2 text-primary">
          <Pyramid className="size-7" strokeWidth={2.25} aria-hidden="true" />
          <span className="text-2xl font-extrabold">Prisma</span>
        </div>

        <UserMenu />
      </div>
    </header>
  )
}

export default AppHeader
