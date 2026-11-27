# Documento do TCC (LaTeX)

Código-fonte do Trabalho de Conclusão de Curso. O documento mestre é
[`main.tex`](main.tex); o texto está dividido por seções em
[`sections/`](sections); as figuras e tabelas em [`figures/`](figures) e
[`tables/`](tables) são **geradas pelo pipeline de análise** em
`../data/analytics` (ver o README de lá).

## Estrutura

```
latex/
├── main.tex          # documento mestre (preâmbulo, timbre, ordem das seções)
├── sections/         # uma seção por arquivo (introducao, metodologia, ...)
├── figures/          # figuras geradas (make_figures.py)  — versionadas
├── tables/           # tabelas .tex geradas (make_tables.py) — versionadas
├── timbre/           # imagens obrigatórias do papel timbrado da instituição
└── main.pdf          # PDF final (entregável) — versionado
```

> As figuras/tabelas são geradas em `data/analytics` e gravadas aqui já
> anonimizadas (P01–P10). Como os dados brutos não vão para o repositório, são
> esses arquivos que permitem compilar o documento sem expor os dados.

## Como compilar

A partir desta pasta (`latex/`), rode **duas vezes** (a 2ª resolve o sumário e as
referências):

```bash
pdflatex main.tex
pdflatex main.tex
```

Ou, em uma etapa: `latexmk -pdf main.tex`.

## Pacotes/módulos LaTeX necessários

Recomenda-se uma distribuição completa (TeX Live full ou MiKTeX). No **MiKTeX**, os
pacotes ausentes são instalados automaticamente no primeiro build (pode ser
preciso habilitar a instalação sob demanda). Pacotes utilizados:

- `extsizes` (classe `extarticle`, 12 pt)
- `babel` + hifenização **português** (`hyphen-portuguese`/`babel-portuguese`)
- `inputenc` (UTF-8), `fontenc` (T1)
- `helvet` (fonte sem serifa, padrão visual do documento)
- `graphicx`, `tikz` (bibliotecas `arrows.meta`, `positioning`,
  `shapes.geometric`, `calc`, `fit`, `backgrounds`), `eso-pic` (timbre)
- `geometry`, `setspace`, `indentfirst`, `titlesec`, `caption`, `booktabs`,
  `float`, `hyperref`

Também são necessárias as fontes Type 1 da família URW Helvetic (geralmente já
incluídas na distribuição).

## Versionamento

O [`.gitignore`](.gitignore) desta pasta ignora apenas os artefatos de
compilação (`*.aux`, `*.log`, `*.toc`, `*.out`, `*.synctex.gz`, `*.fls`,
`*.fdb_latexmk`, etc.). Permanecem versionados os fontes `.tex`, `sections/`,
`timbre/`, `figures/`, `tables/` e o **`main.pdf`** final.
