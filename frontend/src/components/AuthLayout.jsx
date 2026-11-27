import BrandPanel from './BrandPanel.jsx'
import OverlayCarregando from './OverlayCarregando.jsx'

// A coluna branca espelha a estrutura do BrandPanel (topo / meio / rodapé)
// para que o título fique alinhado ao logo e o formulário ao texto central.
// Ao trocar de tela, só a coluna branca anima; o painel roxo fica parado.
// `carregando` cobre a coluna com o overlay enquanto o formulário espera a API.
function AuthLayout({ title, subtitle, children, carregando = false, mensagemCarregando }) {
  return (
    <div className="flex min-h-screen flex-col bg-white font-sans lg:flex-row">
      <BrandPanel />

      <main className="flex flex-1 items-center justify-center px-6 py-5 sm:px-10 sm:py-10 lg:min-h-screen lg:items-stretch lg:pt-[clamp(2rem,10dvh,5rem)] lg:pb-[clamp(1.5rem,5dvh,2.5rem)]">
        <div className="relative flex w-full max-w-md animate-entrar flex-col" aria-busy={carregando}>
          <header className="lg:min-h-16">
            <h2 className="text-2xl font-bold text-slate-900 sm:text-3xl lg:leading-8">{title}</h2>
            <p className="mt-1 text-sm text-slate-500 sm:mt-2 sm:text-base">{subtitle}</p>
          </header>

          {/* No celular título e formulário ficam juntos, centralizados como um bloco; no desktop o
              formulário se alinha ao texto do meio da parte roxa */}
          <div className="mt-5 flex flex-col justify-center sm:mt-8 lg:mt-0 lg:flex-1">{children}</div>

          {/* Mesmo espaço ocupado pelo rodapé da parte roxa (hr 1px + 16px + linha de 20px) */}
          <div aria-hidden="true" className="hidden h-[37px] lg:mt-[clamp(1.5rem,10dvh,80.5px)] lg:block" />

          {carregando && <OverlayCarregando mensagem={mensagemCarregando} />}
        </div>
      </main>
    </div>
  )
}

export default AuthLayout
