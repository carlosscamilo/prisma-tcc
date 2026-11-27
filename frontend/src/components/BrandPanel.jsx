import { Info, Pyramid } from 'lucide-react'

function BrandPanel() {
  return (
    <aside className="flex flex-col bg-primary px-6 py-5 text-white sm:p-10 lg:min-h-screen lg:w-1/2 lg:pt-[clamp(2rem,10dvh,5rem)] lg:pb-[clamp(1.5rem,5dvh,2.5rem)]">
      <header className="lg:min-h-16">
        <div className="flex items-center gap-2">
          <Pyramid className="size-7" strokeWidth={2.25} aria-hidden="true" />
          <span className="text-2xl font-extrabold">Prisma</span>
        </div>
        <p className="mt-1 text-xs font-semibold uppercase tracking-wider text-primary-100">
          Pesquisa Acadêmica de TCC
        </p>
      </header>

      {/* No celular (painel empilhado em cima do formulário) fica só o logo e o título,
          para o topo ocupar menos espaço */}
      <section className="mt-3 flex flex-1 flex-col justify-center sm:mt-6 lg:mt-0">
        <h1 className="max-w-lg font-display text-xl font-semibold leading-tight sm:text-[32px]">
          O futuro da programação na era da inteligência artificial.
        </h1>
        <p className="mt-4 hidden max-w-lg text-base leading-relaxed text-primary-100 lg:block">
          Participe deste estudo científico voltado para mapear as
          transformações reais, desafios e oportunidades no mercado de
          desenvolvimento brasileiro.
        </p>
      </section>

      <footer className="hidden lg:mt-[clamp(1.5rem,10dvh,80.5px)] lg:block">
        <hr className="h-px border-0 bg-linear-to-r from-primary-200 to-primary-500" />
        <div className="mt-4 flex items-center gap-2 text-sm text-primary-100">
          <Info className="size-4 shrink-0" aria-hidden="true" />
          <span>Iniciativa de fomento à pesquisa em Ciência da Computação.</span>
        </div>
      </footer>
    </aside>
  )
}

export default BrandPanel
