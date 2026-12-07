"""Análise dos dados do questionário v3 (delegação a agentes de IA e autonomia percebida).

Uso (a partir da pasta "trabalho escrito"):
    analise/.venv/Scripts/python analise/analise.py

Entrada: dados/respostas.csv, em formato longo (uma linha por resposta marcada).
Saída:   analise/saida/  (dados limpos, tabelas em CSV e LaTeX, figuras em PDF e PNG,
         respostas abertas para codificação e um resumo em resultados.md).

O estudo é exploratório: com n pequeno, os testes servem de apoio à descrição.
Todos os testes são não paramétricos (escalas ordinais) e os p-valores das
correlações também saem corrigidos por Holm, por serem muitas comparações.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from scipy import stats

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BASE = Path(__file__).resolve().parent
DADOS = BASE.parent / "dados" / "respostas.csv"
SAIDA = BASE / "saida"
TAB = SAIDA / "tabelas"
FIG = SAIDA / "figuras"

SEMENTE = 2026
N_REAMOSTRAS = 10_000
RAPIDO_FRACAO_MEDIANA = 0.5  # sinaliza quem respondeu em menos da metade do tempo mediano
# Análise de sensibilidade: refeita sem estes participantes. O 16 é o único que combina resposta
# rápida (6 min) com linha reta no bloco 3 e no 4.2. Os outros rápidos não foram retirados: o
# tempo mediano está inflado por pausas (o questionário permite parar e continuar depois).
SUSPEITOS = [16]

# ---------------------------------------------------------------------------
# Dicionário de dados: rótulos de cada escala e o código do primeiro rótulo.
# O script confere se o código do CSV bate com a posição do rótulo aqui.
# ---------------------------------------------------------------------------

FREQ5 = ["Nunca", "Raramente", "Às vezes", "Frequentemente", "Sempre"]
CONC5 = ["Discordo totalmente", "Discordo", "Não concordo nem discordo", "Concordo", "Concordo totalmente"]
CONF5 = ["Nada confiante", "Um pouco confiante", "Moderadamente confiante", "Muito confiante", "Extremamente confiante"]
MUD5 = ["Diminuiu muito", "Diminuiu um pouco", "Não mudou", "Aumentou um pouco", "Aumentou muito"]
DELEG = ["Faço sem IA", "A IA ajuda, eu escrevo", "Divido com a IA", "A IA faz, eu reviso", "A IA faz, eu não reviso"]
NAO_FACO = "Não faço essa tarefa"
FERRAMENTAS = ["Autocompletar", "Conversa", "IDE com agente", "Agente de terminal", "Outra"]
ATIV_45 = ["Projetar classes ou módulos", "Usar um depurador", "Projeto completo, do início ao fim", "Resolver só com a documentação"]

# chave -> (texto curto, rótulos, código do primeiro rótulo)
ITENS: dict[str, tuple[str, list[str], int]] = {
    "1.1": ("Perfil", ["Estudante de graduação", "Estudante de pós-graduação", "Profissional", "Estudante e profissional"], 1),
    "1.3": ("Ferramenta mais usada", FERRAMENTAS, 1),
    "1.4": ("Frequência de uso", ["Raramente", "Mensalmente", "Semanalmente", "Diariamente", "Em quase toda tarefa"], 1),
    "2.1": ("Jeito mais comum de trabalhar", ["Trabalho sozinho, sem IA", "Começo sozinho e uso IA se travar",
                                              "Misturo trabalho próprio e IA o tempo todo",
                                              "Começo pela IA e assumo se precisar",
                                              "Deixo a IA fazer e só confiro o resultado"], 1),
    "2.2": ("Modo de uso mais comum", ["Autocompletar", "Seleção", "Conversa", "Agente supervisionado", "Agente com autonomia"], 1),
    "2.3": ("Pede à IA antes de tentar entender", FREQ5, 1),
    "2.4": ("Delegação em código ou tecnologia desconhecida", ["Bem menos", "Menos", "O mesmo", "Mais", "Bem mais"], 1),
    "2.5a": ("Define restrições explícitas", FREQ5, 1),
    "2.5b": ("Usa arquivos de regras ou contexto", FREQ5, 1),
    "2.5c": ("Pede um plano antes", FREQ5, 1),
    "2.5d": ("Deixa o agente decidir", FREQ5, 1),
    "2.6a": ("Não usa: faz parte do meu ofício", FREQ5, 1),
    "2.6b": ("Não usa: não teria como verificar", FREQ5, 1),
    "2.6c": ("Não usa: veem mal o uso de IA", FREQ5, 1),
    "2.7": ("Usa porque é esperado", FREQ5, 1),
    "3.1": ("Entender o problema ou requisitos", DELEG, 1),
    "3.2": ("Planejar a solução ou arquitetura", DELEG, 1),
    "3.3": ("Entender código existente", DELEG, 1),
    "3.4": ("Escrever código novo", DELEG, 1),
    "3.5": ("Modificar ou refatorar código", DELEG, 1),
    "3.6": ("Depurar e corrigir erros", DELEG, 1),
    "3.7": ("Escrever testes e verificar", DELEG, 1),
    "3.8": ("Configurar ambiente e executar comandos", DELEG, 1),
    "3.9": ("Escrever documentação", DELEG, 1),
    "3.10": ("Aprender conceito ou tecnologia nova", DELEG, 1),
    "4.1": ("Confiança para programar sem IA", CONF5, 1),
    "4.2a": ("Sem IA: entender código alheio", CONC5, 1),
    "4.2b": ("Sem IA: planejar a solução", CONC5, 1),
    "4.2c": ("Sem IA: escrever o código", CONC5, 1),
    "4.2d": ("Sem IA: encontrar e corrigir erros", CONC5, 1),
    "4.3": ("Travado ou frustrado sem a IA", CONC5, 1),
    "4.4": ("Consigo explicar o que a IA mudou", CONC5, 1),
    "5.1": ("Dependência da IA", MUD5, 1),
    "5.2": ("Capacidade de programar sem IA", MUD5, 1),
    "5.3": ("Aprendizado com os problemas", MUD5, 1),
    "6.1": ("Acredito mesmo sem ter certeza", CONC5, 1),
    "6.A": ("Checagem de atenção", CONC5, 1),
    "6.2": ("Confio na ferramenta", CONC5, 1),
    "6.3": ("Confiança para avaliar o código da IA", CONF5, 1),
    "7.1": ("Anos programando", ["Menos de 1", "1–2", "3–5", "6–10", "Mais de 10"], 1),
    "7.2": ("Anos trabalhando com software", ["Não trabalho", "Menos de 2", "2–5", "6–10", "Mais de 10"], 0),
    "7.3": ("Nível autoavaliado", ["Iniciante", "Intermediário", "Avançado", "Especialista"], 1),
    "7.4": ("Tempo de uso de IA", ["Menos de 6 meses", "6–12 meses", "1–2 anos", "Mais de 2 anos"], 1),
    "7.5": ("Posição da empresa ou instituição", ["Proíbe", "Restringe", "Não há política ou é neutra", "Incentiva", "Exige"], 1),
    "7.6": ("Anos na graduação", ["1 ano", "2 anos", "3 anos", "4 anos", "5 anos", "6 anos ou mais"], 1),
}
MULTIPLA = {"1.2": FERRAMENTAS, "4.5": ATIV_45}
NAO_SEI = {"7.5": "Não sei", "4.5": "Nenhuma dessas"}
TAREFAS = [f"3.{i}" for i in range(1, 11)]
AUTONOMIA_42 = ["4.2a", "4.2b", "4.2c", "4.2d"]

# Paleta (dataviz: rampa azul ordinal; divergente azul <-> vermelho com meio cinza)
AZUL_ORDINAL = ["#b6d5f8", "#6aabf1", "#257de0", "#1757ac", "#0e3d7e"]
DIVERGENTE = ["#ec4647", "#f5a3a3", "#d9d9d9", "#84b9f3", "#257de0"]
CINZA = "#bdbdbd"
CATEGORICA = ["#257de0", "#f47230"]
TINTA = "#333333"
TINTA_FRACA = "#767676"


# ---------------------------------------------------------------------------
# 1. Leitura e preparação
# ---------------------------------------------------------------------------

def ler_longo() -> pd.DataFrame:
    d = pd.read_csv(DADOS, encoding="utf-8-sig", dtype={"pergunta": str, "subitem": str})
    d["chave"] = d["subitem"].fillna(d["pergunta"])
    return d


def conferir_codigos(d: pd.DataFrame) -> None:
    """Garante que o código numérico de cada opção bate com o dicionário."""
    erros = []
    for (chave, opcao, valor), _ in d.groupby(["chave", "opcao", "valor"], dropna=False):
        if chave in ITENS:
            _, rotulos, inicio = ITENS[chave]
            if opcao == NAO_FACO or opcao == NAO_SEI.get(chave):
                continue
            pos = [i for i, r in enumerate(rotulos) if str(opcao) == r] or \
                  [i for i, r in enumerate(rotulos) if str(opcao).startswith(r)]
            if not pos or pos[0] + inicio != valor:
                erros.append((chave, opcao, valor))
        elif chave in MULTIPLA:
            if opcao == NAO_SEI.get(chave):
                continue
            if not (1 <= valor <= len(MULTIPLA[chave])):
                erros.append((chave, opcao, valor))
    if erros:
        raise ValueError(f"Códigos que não batem com o dicionário: {erros}")


def para_largo(d: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por participante, uma coluna por item."""
    simples = d[d["chave"].isin(ITENS)].copy()
    # "Não faço essa tarefa" e "Não sei" viram ausentes (não são o ponto mais baixo da escala)
    simples.loc[simples["opcao"].isin([NAO_FACO, NAO_SEI["7.5"]]), "valor"] = np.nan
    largo = simples.pivot(index="participante", columns="chave", values="valor")

    for chave, rotulos in MULTIPLA.items():
        sub = d[d["chave"] == chave]
        for i, rotulo in enumerate(rotulos, start=1):
            col = f"{chave}_{i}"
            largo[col] = sub[sub["valor"] == i].groupby("participante").size().reindex(largo.index).notna().astype(int)
    largo["autoeficacia_contagem"] = largo[[f"4.5_{i}" for i in range(1, 5)]].sum(axis=1)

    largo["tempo_min"] = d.groupby("participante")["tempo_seg"].first() / 60
    textos = d[d["chave"] == "5.4"].set_index("participante")["texto"]
    largo["5.4_texto"] = textos.reindex(largo.index)
    largo["nao_faz_tarefa"] = (
        d[(d["pergunta"] == "3") & (d["opcao"] == NAO_FACO)].groupby("participante").size().reindex(largo.index).fillna(0)
    )
    return largo


def marcar_qualidade(df: pd.DataFrame) -> pd.DataFrame:
    df["passou_checagem"] = df["6.A"] == 4
    limite = RAPIDO_FRACAO_MEDIANA * df["tempo_min"].median()
    df["rapido"] = df["tempo_min"] < limite
    # respostas em linha reta: mesmo valor em todas as tarefas do bloco 3 e em todo o 4.2
    df["linha_reta_b3"] = df[TAREFAS].nunique(axis=1) == 1
    df["linha_reta_42"] = df[AUTONOMIA_42].nunique(axis=1) == 1
    return df


def criar_indices(df: pd.DataFrame) -> pd.DataFrame:
    respondidas = df[TAREFAS].notna().sum(axis=1)
    df["delegacao"] = df[TAREFAS].mean(axis=1).where(respondidas >= 7)
    df["autonomia"] = df[AUTONOMIA_42].mean(axis=1)
    df["grupo_trabalho"] = np.where(df["1.1"].isin([3, 4]), "Trabalha", "Só estuda")
    df["grupo_nivel"] = np.where(df["7.3"] >= 3, "Avançado ou especialista", "Iniciante ou intermediário")
    # Critério complementar: corte de experiência profissional de Ferino et al. (2026). O item 7.2 só
    # permite cortar em "menos de 2 anos"; quem não trabalha (código 0) fica entre os iniciantes.
    df["grupo_experiencia"] = np.where(df["7.2"] >= 2, "Experiente (2 anos ou mais)",
                                       "Iniciante (menos de 2 anos ou não trabalha)")
    return df


# ---------------------------------------------------------------------------
# 2. Funções estatísticas
# ---------------------------------------------------------------------------

def alfa_cronbach(itens: pd.DataFrame) -> float:
    itens = itens.dropna()
    k = itens.shape[1]
    var_total = itens.sum(axis=1).var(ddof=1)
    if k < 2 or var_total == 0:
        return float("nan")
    return k / (k - 1) * (1 - itens.var(ddof=1).sum() / var_total)


def spearman_completo(x: pd.Series, y: pd.Series, rng: np.random.Generator) -> dict:
    par = pd.concat([x, y], axis=1).dropna()
    a, b = par.iloc[:, 0].to_numpy(), par.iloc[:, 1].to_numpy()
    n = len(par)
    if n < 4 or np.unique(a).size < 2 or np.unique(b).size < 2:
        return {"n": n, "rho": np.nan, "ic95_inf": np.nan, "ic95_sup": np.nan, "p": np.nan}
    rho = stats.spearmanr(a, b).statistic
    # p por permutação (não depende de aproximação para n pequeno)
    perm = stats.permutation_test(
        (a, b), lambda u, v: stats.spearmanr(u, v).statistic,
        permutation_type="pairings", n_resamples=N_REAMOSTRAS, rng=rng,
    )
    # IC 95% por bootstrap percentil (reamostra participantes)
    boot = []
    for _ in range(N_REAMOSTRAS):
        idx = rng.integers(0, n, n)
        if np.unique(a[idx]).size > 1 and np.unique(b[idx]).size > 1:
            boot.append(stats.spearmanr(a[idx], b[idx]).statistic)
    inf, sup = np.percentile(boot, [2.5, 97.5])
    return {"n": n, "rho": rho, "ic95_inf": inf, "ic95_sup": sup, "p": perm.pvalue}


def holm(p: pd.Series) -> pd.Series:
    validos = p.dropna().sort_values()
    m = len(validos)
    ajustado = np.maximum.accumulate([min(1.0, (m - i) * v) for i, v in enumerate(validos)])
    return pd.Series(ajustado, index=validos.index).reindex(p.index)


def mann_whitney(x: pd.Series, y: pd.Series) -> dict:
    x, y = x.dropna(), y.dropna()
    r = stats.mannwhitneyu(x, y, alternative="two-sided", method="auto")
    # correlação bisserial de postos: efeito entre -1 e 1
    rbc = 2 * r.statistic / (len(x) * len(y)) - 1
    return {"n1": len(x), "n2": len(y), "mediana1": x.median(), "mediana2": y.median(),
            "U": r.statistic, "p": r.pvalue, "r_bisserial": rbc}


# ---------------------------------------------------------------------------
# 3. Tabelas
# ---------------------------------------------------------------------------

def tabela_frequencias(df: pd.DataFrame, chaves: list[str]) -> pd.DataFrame:
    linhas = []
    for chave in chaves:
        texto, rotulos, inicio = ITENS[chave]
        col = df[chave]
        n = col.notna().sum()
        linha = {"item": chave, "texto": texto, "n": n}
        for i, r in enumerate(rotulos):
            linha[r] = int((col == i + inicio).sum())
        linha["mediana"] = col.median()
        linha["IIQ"] = col.quantile(0.75) - col.quantile(0.25)
        linhas.append(linha)
    return pd.DataFrame(linhas)


def perfil(df: pd.DataFrame) -> pd.DataFrame:
    linhas = []
    for chave in ["1.1", "1.3", "1.4", "7.1", "7.2", "7.3", "7.4", "7.5", "7.6"]:
        texto, rotulos, inicio = ITENS[chave]
        for i, r in enumerate(rotulos):
            c = int((df[chave] == i + inicio).sum())
            if c:
                linhas.append({"variável": texto, "categoria": r, "n": c, "%": 100 * c / len(df)})
        if chave == "7.5" and df[chave].isna().any():
            c = int(df[chave].isna().sum())
            linhas.append({"variável": texto, "categoria": "Não sei", "n": c, "%": 100 * c / len(df)})
    for i, r in enumerate(FERRAMENTAS[:4], start=1):
        c = int(df[f"1.2_{i}"].sum())
        linhas.append({"variável": "Ferramentas usadas (múltipla)", "categoria": r, "n": c, "%": 100 * c / len(df)})
    return pd.DataFrame(linhas)


def salvar(tab: pd.DataFrame, nome: str, legenda: str, casas: int = 2) -> None:
    tab.to_csv(TAB / f"{nome}.csv", index=False, encoding="utf-8-sig")
    tex = tab.to_latex(index=False, float_format=lambda v: f"{v:.{casas}f}".replace(".", "{,}"),
                       na_rep="--", escape=True)
    tex = (f"% Gerado por analise/analise.py; não editar à mão.\n"
           f"\\begin{{table}}[htbp]\n\\centering\n\\small\n\\caption{{{legenda}}}\n"
           f"\\label{{tab:{nome}}}\n\\resizebox{{\\linewidth}}{{!}}{{%\n{tex}}}\n\\end{{table}}\n")
    (TAB / f"{nome}.tex").write_text(tex, encoding="utf-8")


# ---------------------------------------------------------------------------
# 4. Figuras
# ---------------------------------------------------------------------------

def estilo() -> None:
    plt.rcParams.update({
        "font.size": 9, "axes.edgecolor": TINTA_FRACA, "axes.labelcolor": TINTA,
        "xtick.color": TINTA_FRACA, "ytick.color": TINTA, "text.color": TINTA,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "savefig.bbox": "tight", "savefig.dpi": 300, "pdf.fonttype": 42,
    })


def salvar_fig(fig: plt.Figure, nome: str) -> None:
    fig.savefig(FIG / f"{nome}.pdf")
    fig.savefig(FIG / f"{nome}.png")
    plt.close(fig)


def barras_empilhadas(ax, contagens: pd.DataFrame, cores: list[str], centro: int | None) -> None:
    """Barras horizontais em %; se centro for dado, alinha o meio dessa categoria no zero."""
    pct = contagens.div(contagens.sum(axis=1), axis=0) * 100
    for y, (_, linha) in enumerate(pct.iterrows()):
        esquerda = 0.0
        if centro is not None:
            esquerda = -(linha.iloc[:centro].sum() + linha.iloc[centro] / 2)
        for j, v in enumerate(linha):
            if v > 0:
                ax.barh(y, v, left=esquerda, color=cores[j], edgecolor="white", linewidth=1.5, height=0.7)
                if v >= 12:
                    claro = cores[j] in (AZUL_ORDINAL[2], AZUL_ORDINAL[3], AZUL_ORDINAL[4], DIVERGENTE[0], DIVERGENTE[4])
                    ax.text(esquerda + v / 2, y, f"{v:.0f}%", ha="center", va="center", fontsize=7.5,
                            color="white" if claro else TINTA)
            esquerda += v
    ax.set_yticks(range(len(pct)), [f"{k}  {ITENS[k][0]}" for k in pct.index])
    ax.invert_yaxis()
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_formatter(lambda v, _: f"{abs(v):.0f}%")
    if centro is not None:
        ax.axvline(0, color=TINTA_FRACA, linewidth=0.8, zorder=0)
        ax.set_xlim(-100, 100)
    else:
        ax.set_xlim(0, 100)


def legenda_topo(ax, rotulos: list[str], cores: list[str], ncol: int) -> None:
    alcas = [plt.Rectangle((0, 0), 1, 1, color=c) for c in cores]
    ax.legend(alcas, rotulos, loc="lower left", bbox_to_anchor=(0, 1.02), ncol=ncol, frameon=False,
              fontsize=8, handlelength=1.2, columnspacing=1.2)


def figura_tarefas(df: pd.DataFrame) -> list[str]:
    ordem = df[TAREFAS].mean().sort_values(ascending=False).index.tolist()
    cont = pd.DataFrame({r: (df[ordem] == i + 1).sum() for i, r in enumerate(DELEG)})
    rotulos, cores = list(DELEG), list(AZUL_ORDINAL)
    if df["nao_faz_tarefa"].sum() > 0:
        cont[NAO_FACO] = df[ordem].isna().sum()
        rotulos.append(NAO_FACO)
        cores.append(CINZA)
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    barras_empilhadas(ax, cont, cores, centro=None)
    legenda_topo(ax, rotulos, cores, ncol=3)
    ax.set_xlabel(f"Participantes (n = {len(df)}); tarefas ordenadas pela delegação média")
    salvar_fig(fig, "fig_delegacao_tarefas")
    return ordem


def figura_likert(df: pd.DataFrame, chaves: list[str], rotulos: list[str], nome: str, altura: float) -> None:
    cont = pd.DataFrame({r: (df[chaves] == i + 1).sum() for i, r in enumerate(rotulos)})
    fig, ax = plt.subplots(figsize=(7.2, altura))
    barras_empilhadas(ax, cont, DIVERGENTE, centro=2)
    legenda_topo(ax, rotulos, DIVERGENTE, ncol=5 if max(map(len, rotulos)) < 20 else 3)
    ax.set_xlabel(f"Participantes (n = {len(df)})")
    salvar_fig(fig, nome)


def figura_dispersao(df: pd.DataFrame) -> None:
    rng = np.random.default_rng(SEMENTE)
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.spines["left"].set_visible(True)
    marcadores = {"Iniciante ou intermediário": "o", "Avançado ou especialista": "s"}
    for cor, (grupo, m) in zip(CATEGORICA, marcadores.items()):
        sub = df[df["grupo_nivel"] == grupo]
        # pequeno deslocamento aleatório só para separar pontos repetidos
        ax.scatter(sub["delegacao"] + rng.uniform(-0.04, 0.04, len(sub)), sub["autonomia"] + rng.uniform(-0.06, 0.06, len(sub)), s=42, marker=m,
                   color=cor, edgecolor="white", linewidth=1.5, label=f"{grupo} (n = {len(sub)})", zorder=3)
    ax.set_xlabel("Delegação média nas 10 tarefas (1 = faço sem IA, 5 = IA faz sem revisão)\n"
                  "(pontos levemente deslocados para não se sobreporem)")
    ax.set_ylabel("Autonomia percebida sem IA (média do 4.2, 1 a 5)")
    ax.set_xlim(1, 5)
    ax.set_ylim(1, 5.3)
    ax.grid(color="#e6e6e6", linewidth=0.6)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    salvar_fig(fig, "fig_delegacao_autonomia")


# ---------------------------------------------------------------------------
# 5. Testes reaproveitados na análise principal e na de sensibilidade
# ---------------------------------------------------------------------------

PARES = [
    ("H1", "1.4", "delegacao"), ("H1", "7.4", "delegacao"),
    ("H3", "6.2", "delegacao"), ("H3", "6.1", "delegacao"), ("H3", "6.2", "2.1"),
    ("H4", "autonomia", "delegacao"), ("H4", "4.1", "delegacao"), ("H4", "autoeficacia_contagem", "delegacao"),
    ("H4", "4.1", "2.1"), ("H4", "2.3", "4.1"),
    ("H5", "7.3", "6.1"), ("H5", "7.3", "6.2"), ("H5", "7.1", "6.1"), ("H5", "7.1", "6.2"),
    ("Extra", "delegacao", "5.2"), ("Extra", "6.3", "6.1"), ("Extra", "4.3", "delegacao"),
]
VARS_GRUPO = ["delegacao", "autonomia", "4.1", "6.1", "6.2", "6.3", "5.2"]
NOMES = {"delegacao": "Delegação (bloco 3)", "autonomia": "Autonomia (4.2)",
         "autoeficacia_contagem": "Autoeficácia (4.5)"}


def rotulo_var(v: str) -> str:
    return NOMES.get(v, f"{v} {ITENS.get(v, ('',))[0]}")


def correlacoes(df: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    linhas = [{"hipótese": h, "x": rotulo_var(x), "y": rotulo_var(y), **spearman_completo(df[x], df[y], rng)}
              for h, x, y in PARES]
    corr = pd.DataFrame(linhas)
    corr["p_holm"] = holm(corr["p"])
    return corr


def comparacao_grupos(df: pd.DataFrame, coluna: str, grupo1: str, grupo2: str) -> pd.DataFrame:
    linhas = []
    for v in VARS_GRUPO:
        g = df.groupby(coluna)[v]
        r = mann_whitney(g.get_group(grupo1), g.get_group(grupo2))
        linhas.append({"variável": rotulo_var(v), **r})
    mw = pd.DataFrame(linhas)
    mw["p_holm"] = holm(mw["p"])
    return mw


def comparacao_nivel(df: pd.DataFrame) -> pd.DataFrame:
    return comparacao_grupos(df, "grupo_nivel", "Iniciante ou intermediário", "Avançado ou especialista")


def comparacao_experiencia(df: pd.DataFrame) -> pd.DataFrame:
    return comparacao_grupos(df, "grupo_experiencia", "Iniciante (menos de 2 anos ou não trabalha)",
                             "Experiente (2 anos ou mais)")


def correlacao_por_nivel(df: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """Autonomia × delegação dentro de cada nível autoavaliado (a metodologia prevê a análise separada)."""
    linhas = [{"grupo": "Todos", **spearman_completo(df["autonomia"], df["delegacao"], rng)}]
    for grupo, sub in df.groupby("grupo_nivel"):
        linhas.append({"grupo": grupo, **spearman_completo(sub["autonomia"], sub["delegacao"], rng)})
    return pd.DataFrame(linhas)


def friedman_tarefas(df: pd.DataFrame) -> tuple[float, float, float, int]:
    completos = df[TAREFAS].dropna()
    fr = stats.friedmanchisquare(*[completos[c] for c in TAREFAS])
    w = fr.statistic / (len(completos) * (len(TAREFAS) - 1))
    return fr.statistic, fr.pvalue, w, len(completos)


def sensibilidade(df: pd.DataFrame, corr: pd.DataFrame, mw: pd.DataFrame) -> list[str]:
    """Refaz Friedman, correlações e Mann-Whitney sem os SUSPEITOS e compara com a análise principal."""
    sem = df.drop(index=[p for p in SUSPEITOS if p in df.index])
    if len(sem) == len(df):
        return []
    rng = np.random.default_rng(SEMENTE)  # semente própria: o resultado não depende da ordem das análises
    corr_s, mw_s = correlacoes(sem, rng), comparacao_nivel(sem)

    comp_corr = corr[["hipótese", "x", "y", "rho", "p_holm"]].copy()
    comp_corr["rho_sem"] = corr_s["rho"]
    comp_corr["p_holm_sem"] = corr_s["p_holm"]
    comp_mw = mw[["variável", "r_bisserial", "p", "p_holm"]].copy()
    comp_mw["r_bisserial_sem"] = mw_s["r_bisserial"]
    comp_mw["p_sem"] = mw_s["p"]
    comp_mw["p_holm_sem"] = mw_s["p_holm"]

    ids = ", ".join(map(str, SUSPEITOS))
    salvar(comp_corr, "sensibilidade_correlacoes",
           f"Sensibilidade: correlações com todos (n = {len(df)}) e sem o participante {ids} (n = {len(sem)})")
    salvar(comp_mw, "sensibilidade_mann_whitney",
           f"Sensibilidade: Mann-Whitney por nível com todos e sem o participante {ids}")

    chi, p, w, n = friedman_tarefas(sem)
    mudou_corr = comp_corr[(comp_corr["p_holm"] < 0.05) != (comp_corr["p_holm_sem"] < 0.05)]
    mudou_mw = comp_mw[(comp_mw["p_holm"] < 0.05) != (comp_mw["p_holm_sem"] < 0.05)]
    mudancas = [f"{r.x} × {r.y}" for r in mudou_corr.itertuples()] + list(mudou_mw["variável"])
    return ["## Sensibilidade (sem o participante " + ids + ")", "",
            f"- Retirado: {ids} (resposta rápida e linha reta no bloco 3 e no 4.2); n = {len(sem)}.",
            f"- Friedman (H2): chi² = {chi:.2f}, p = {p:.4f}, W de Kendall = {w:.2f} (n = {n}).",
            "- Resultados que mudam de lado do limiar p_holm < 0,05: " + ("; ".join(mudancas) or "nenhum") + ".",
            "", comp_corr.round(3).to_markdown(index=False), "", comp_mw.round(3).to_markdown(index=False), ""]


# ---------------------------------------------------------------------------
# 6. Execução
# ---------------------------------------------------------------------------

def main() -> None:
    for p in (TAB, FIG):
        p.mkdir(parents=True, exist_ok=True)
    estilo()
    rng = np.random.default_rng(SEMENTE)
    rel: list[str] = ["# Resultados gerados por analise/analise.py", ""]

    longo = ler_longo()
    conferir_codigos(longo)
    df = criar_indices(marcar_qualidade(para_largo(longo)))
    total = len(df)
    df = df[df["passou_checagem"]].copy()

    # --- Qualidade e amostra ---
    rel += ["## Amostra e qualidade", "",
            f"- Participantes completos no CSV: {total}; passaram na checagem de atenção: {len(df)}.",
            f"- Tempo de resposta (min): mediana {df['tempo_min'].median():.1f}, média {df['tempo_min'].mean():.1f}, "
            f"mínimo {df['tempo_min'].min():.1f}, máximo {df['tempo_min'].max():.1f}.",
            f"- Respostas rápidas (< {RAPIDO_FRACAO_MEDIANA:.0%} da mediana, "
            f"{RAPIDO_FRACAO_MEDIANA * df['tempo_min'].median():.1f} min): "
            f"{', '.join(map(str, df.index[df['rapido']])) or 'nenhuma'}.",
            f"- Linha reta no bloco 3: {', '.join(map(str, df.index[df['linha_reta_b3']])) or 'nenhuma'}; "
            f"no 4.2: {', '.join(map(str, df.index[df['linha_reta_42']])) or 'nenhuma'}.",
            f"- Marcaram \"Não faço essa tarefa\" alguma vez: {int((df['nao_faz_tarefa'] > 0).sum())}.",
            "- Ninguém foi excluído além da checagem; rápidos e linha reta só são sinalizados. A análise "
            f"de sensibilidade refaz os testes sem {', '.join(map(str, SUSPEITOS))}.", ""]

    df.drop(columns=["5.4_texto"]).to_csv(SAIDA / "dados_limpos.csv", encoding="utf-8-sig")
    abertas = df[["5.4_texto"]].rename(columns={"5.4_texto": "resposta"})
    abertas["codigos"] = ""
    abertas["tema"] = ""
    arquivo_abertas = SAIDA / "respostas_abertas_5_4.csv"
    if arquivo_abertas.exists():
        # Mantém a codificação já feita à mão (colunas codigos e tema) ao rodar o script de novo
        anterior = pd.read_csv(arquivo_abertas, encoding="utf-8-sig", index_col=0, dtype=str).fillna("")
        anterior.index = anterior.index.astype(abertas.index.dtype)
        for col in ("codigos", "tema"):
            if col in anterior:
                abertas[col] = anterior[col].reindex(abertas.index).fillna("")
    abertas.to_csv(arquivo_abertas, encoding="utf-8-sig")

    # --- Perfil ---
    salvar(perfil(df), "perfil", f"Perfil dos participantes (n = {len(df)})", casas=1)

    # --- Frequências por bloco ---
    blocos = {
        "freq_bloco2": (["2.1", "2.2", "2.3", "2.4", "2.7"], "Profundidade da delegação"),
        "freq_bloco2_agentes": (["2.5a", "2.5b", "2.5c", "2.5d"], "Controle do agente (só quem usa agentes)"),
        "freq_bloco2_motivos": (["2.6a", "2.6b", "2.6c"], "Motivos para não usar IA"),
        "freq_bloco3": (TAREFAS, "Delegação por tipo de tarefa"),
        "freq_bloco4": (["4.1"] + AUTONOMIA_42 + ["4.3", "4.4"], "Autonomia percebida sem IA"),
        "freq_bloco5": (["5.1", "5.2", "5.3"], "Mudança percebida"),
        "freq_bloco6": (["6.1", "6.2", "6.3"], "Confiança na ferramenta"),
    }
    for nome, (chaves, legenda) in blocos.items():
        salvar(tabela_frequencias(df, chaves), nome, legenda, casas=1)

    ativ = pd.DataFrame({"atividade": ATIV_45, "n": [int(df[f"4.5_{i}"].sum()) for i in range(1, 5)]})
    ativ["%"] = 100 * ativ["n"] / len(df)
    salvar(ativ, "freq_4_5", "Atividades que conseguiria fazer sem IA (4.5)", casas=1)

    # --- Índices e consistência interna ---
    alfa_b3 = alfa_cronbach(df[TAREFAS])
    alfa_42 = alfa_cronbach(df[AUTONOMIA_42])
    indices = df[["delegacao", "autonomia", "autoeficacia_contagem", "4.1", "6.1", "6.2"]].describe().T
    salvar(indices.reset_index().rename(columns={"index": "índice"}), "indices", "Índices compostos")
    rel += ["## Índices", "",
            f"- Delegação (média do bloco 3): mediana {df['delegacao'].median():.2f}; alfa de Cronbach {alfa_b3:.2f}.",
            f"- Autonomia (média do 4.2a–d): mediana {df['autonomia'].median():.2f}; alfa de Cronbach {alfa_42:.2f}.",
            f"- Autoeficácia (contagem do 4.5, 0–4): mediana {df['autoeficacia_contagem'].median():.0f}.",
            "- Com n pequeno, o alfa é instável; relatar como indicativo.", ""]

    # --- H2: delegação por tipo de tarefa ---
    ordem = figura_tarefas(df)
    completos = df[TAREFAS].dropna()
    fr = stats.friedmanchisquare(*[completos[c] for c in TAREFAS])
    w_kendall = fr.statistic / (len(completos) * (len(TAREFAS) - 1))
    rotina = df[["3.7", "3.8"]].mean(axis=1)
    wx = stats.wilcoxon(rotina, df["3.2"], nan_policy="omit")
    rel += ["## H2: delegação por tarefa", "",
            "- Ordem (mais para menos delegada): " + "; ".join(f"{c} {ITENS[c][0]} ({df[c].mean():.2f})" for c in ordem),
            f"- Friedman: chi² = {fr.statistic:.2f}, gl = {len(TAREFAS) - 1}, p = {fr.pvalue:.4f}, "
            f"W de Kendall = {w_kendall:.2f} (n = {len(completos)}).",
            f"- Testes e configuração (média de 3.7 e 3.8, mediana {rotina.median():.1f}) vs. planejamento "
            f"(3.2, mediana {df['3.2'].median():.1f}): Wilcoxon W = {wx.statistic:.1f}, p = {wx.pvalue:.4f}.", ""]

    corr = correlacoes(df, rng)
    salvar(corr, "correlacoes", "Correlações de Spearman (IC 95\\% por bootstrap; p por permutação)")
    rel += ["## Correlações de Spearman", "", corr.round(3).to_markdown(index=False), ""]
    if df["1.4"].nunique() < 3:
        rel += [f"- Atenção: 1.4 só tem {df['1.4'].nunique()} valores distintos; H1 fica pouco testável.", ""]

    por_nivel = correlacao_por_nivel(df, rng)
    salvar(por_nivel, "correlacao_por_nivel", "Autonomia × delegação, com todos e dentro de cada nível autoavaliado")
    rel += ["## Autonomia × delegação por nível", "", por_nivel.round(3).to_markdown(index=False), ""]

    # --- Comparação entre grupos ---
    mw = comparacao_nivel(df)
    salvar(mw, "mann_whitney_nivel",
           "Iniciante ou intermediário (grupo 1) vs. avançado ou especialista (grupo 2): Mann-Whitney")
    rel += ["## Nível autoavaliado (Mann-Whitney)", "", mw.round(3).to_markdown(index=False), ""]

    # --- Critério complementar: corte de dois anos de experiência profissional ---
    mw_exp = comparacao_experiencia(df)
    salvar(mw_exp, "mann_whitney_experiencia",
           "Menos de 2 anos de experiência ou não trabalha (grupo 1) vs. 2 anos ou mais (grupo 2): Mann-Whitney")
    concord = pd.crosstab(df["grupo_experiencia"], df["grupo_nivel"])
    mesmos = int(((df["grupo_experiencia"].str.startswith("Experiente"))
                  == (df["grupo_nivel"] == "Avançado ou especialista")).sum())
    rel += ["## Corte de dois anos de experiência (Mann-Whitney, complementar)", "",
            f"- Classificados no mesmo grupo pelos dois critérios: {mesmos} de {len(df)}.", "",
            concord.to_markdown(), "", mw_exp.round(3).to_markdown(index=False), ""]

    desc = df.groupby("grupo_trabalho")[VARS_GRUPO].median().T.rename_axis(None)
    desc.index = [rotulo_var(v) for v in desc.index]
    desc.columns = [f"{c} (n = {(df['grupo_trabalho'] == c).sum()}), mediana" for c in desc.columns]
    salvar(desc.reset_index().rename(columns={"index": "variável"}), "grupos_trabalho",
           "Medianas por grupo (só descritivo: grupos pequenos demais para teste)")
    rel += ["## Estudantes vs. quem trabalha (só descritivo)", "", desc.round(2).to_markdown(), ""]

    # --- Sensibilidade: tudo de novo sem os suspeitos ---
    rel += sensibilidade(df, corr, mw)

    # --- Figuras de Likert e dispersão ---
    figura_likert(df, AUTONOMIA_42 + ["4.3", "4.4", "6.1", "6.2"], CONC5, "fig_likert_autonomia_confianca", 3.6)
    figura_likert(df, ["5.1", "5.2", "5.3"], MUD5, "fig_mudanca_percebida", 2.0)
    figura_dispersao(df)

    (SAIDA / "resultados.md").write_text("\n".join(rel), encoding="utf-8")
    print("\n".join(rel))


if __name__ == "__main__":
    main()
