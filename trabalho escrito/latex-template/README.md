# Documento do TCC (LaTeX)

Texto do Trabalho de Conclusão de Curso. O documento mestre é
[`main.tex`](main.tex); cada seção fica em um arquivo de [`sections/`](sections).

## Estrutura

```
latex-template/
├── main.tex              # preâmbulo, dados do trabalho (autor, título...) e ordem das seções
├── sections/             # capa, resumo, introdução, objetivos, referencial, metodologia...
├── referencias.bib       # 645 registros da triagem, com chaves legíveis
├── chaves-citacao.md     # nº da triagem → chave de citação
├── figures/  tables/     # figuras e tabelas do trabalho
├── timbre/               # imagens do papel timbrado da Faculdade Nova Roma
└── _exemplo-original/    # conteúdo do template original (outro TCC), só para consulta
```

Trechos pendentes aparecem **em vermelho** no PDF. No código, procure por
`\pendente{`.

## Como citar

Use as chaves de [`chaves-citacao.md`](chaves-citacao.md):

- `\textcite{robbes2026agentic}` → Robbes et al. (2026)
- `\parencite{robbes2026agentic}` → (ROBBES et al., 2026)

A lista de referências é gerada automaticamente (padrão ABNT, `biblatex-abnt`)
e contém só as obras citadas no texto. Para uma referência que não veio da ACM,
acrescente a entrada em `referencias.bib`.

## Como gerar o PDF no Kiro

1. Instale o **MiKTeX** (distribuição LaTeX para Windows):
   `winget install MiKTeX.MiKTeX` ou https://miktex.org/download.
   No MiKTeX Console, em *Settings*, deixe "Install missing packages on-the-fly"
   como **Always**.
2. **Reinicie o Kiro** (para ele enxergar o `pdflatex` e o `biber` no PATH).
3. Instale a extensão **LaTeX Workshop** (`James-Yu.latex-workshop`) no Kiro.
4. Abra a pasta `trabalho escrito` (ou `latex-template`) e salve qualquer `.tex`:
   o PDF é gerado e abre numa aba ao lado. A configuração está em `.vscode/settings.json`.

A primeira compilação demora alguns minutos, porque o MiKTeX baixa os pacotes
que faltam.

Pela linha de comando, a partir desta pasta:

```bash
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

## Pacotes LaTeX usados

`extsizes`, `babel` (português), `inputenc`, `fontenc`, `helvet`, `graphicx`,
`xcolor`, `tikz`, `eso-pic`, `geometry`, `booktabs`, `tabularx`, `float`,
`setspace`, `indentfirst`, `titlesec`, `caption`, `csquotes`, `biblatex` +
`biblatex-abnt` (com `biber`) e `hyperref`.
