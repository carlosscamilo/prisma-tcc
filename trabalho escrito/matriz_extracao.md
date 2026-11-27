# Matriz de extração — leitura dos 20 artigos

Etapa 4 do `tcc.md`. Artigos e ordem de leitura em `leitura_prioritaria.md`.

## Como preencher

Para cada artigo, preencher os campos abaixo. "—" quando o artigo não traz a informação.

- **Referência:** autores, ano, veículo.
- **População e método:** quem (estudantes/profissionais), n, desenho (survey, experimento, entrevista, logs).
- **Construtos e definições:** como o artigo define delegação, autonomia, dependência, autoeficácia, confiança. Copiar a definição e a fonte citada.
- **Níveis e categorias:** escalas de delegação, tipologias, tipos de tarefa.
- **Instrumento:** perguntas publicadas (texto exato), escala (Likert 5/7), validada ou não, origem; onde está (apêndice, material suplementar).
- **Achados principais:** relações encontradas, sobretudo entre delegação/dependência e autonomia/habilidade.
- **Uso no TCC:** conceito, item do questionário, hipótese ou lacuna.
- **Referências a seguir:** fontes originais de escalas ou conceitos citados.

## Resumo de construtos e instrumentos

Atualizar conforme a leitura avança.

| Construto | Definição adotada (fonte) | Escala/itens candidatos (fonte) | Artigos |
|---|---|---|---|
| Profundidade de delegação | Alocação de agência: "quem detém a autoridade de decisão e quem responde pelas razões em cada etapa" (#230, p. 4); terceirização de etapas cognitivas (#249, p. 8); grau relativo de contribuição da IA (#492, p. 3); níveis de automação de Parasuraman et al. (2000) — a buscar | Q10 do pré-questionário (#492, p. 18); níveis baixo/médio/alto (#492, p. 4) + níveis de agente; quem faz cada etapa — entender, planejar, executar (#249, p. 5); fração do código mantida (#466, p. 9) | #230, #249, #492, #466, #448 |
| Tipo de tarefa | Delegação varia por tarefa e por familiaridade com o código (#230, p. 8–9; #448, p. 2) | Lista de tipos de ajuda (#466, A.2(6), p. 9); tarefas por fase do ciclo de vida (#312, Tabela 6, p. 13); tarefas "chatas" delegadas (#230, p. 8) | #466, #312, #230 |
| Autonomia percebida sem IA | — (definir: capacidade percebida de entender, planejar e executar sem IA, a partir de #249) | **"Confidence in ability to complete coding tasks without GenAI"**, 1–5 (#230, p. 8); confiança para continuar no mesmo código (#249, p. 4); "impacto de parar de usar IA" (#466, A.2(16)); escala de autoeficácia a buscar | #230, #249, #466, #536 |
| Mudança percebida | Dívida de compreensão (#249, p. 2). **Limite:** percepção de mudança subestima a mudança registrada em telemetria (#196, p. 9–11) | Likert de mudança "diminuiu muito → aumentou muito" e item de mudança na dependência (#196, p. 4, 6); "Como seu processo mudou?" (#466, A.2(15)); "sua confiança mudou?" (#536, p. 5) | #196, #466, #536, #249 |
| Confiança / dependência | Dependência apropriada: "depender da IA quando está certa e de si quando não está" (Bo et al., 2025, via #448, p. 2); níveis de dependência e de controle (#448, p. 3); confiança como atitude, modelo MATCH (#536) | Escala de 6 itens de Amoozadeh et al. (2024) (#536, p. 6); confiança em avaliar a saída da IA, 1–5 (#230, p. 8); atribuição de responsabilidade (#492, p. 21) | #448, #536, #230, #492 |

---

## Bloco A — Delegação e seus níveis

### #230 — From Junior to Senior: Allocating Agency and Navigating Professional Growth in Agentic AI-Mediated SE

Páginas = página do PDF do arXiv (2602.00496v2).

- **Referência:** Feng, Yun, Wang (ETH Zürich). CHI '26. arXiv 2602.00496.
- **População e método:** 20 engenheiros profissionais nos EUA e no Canadá, verão de 2025 (p. 4, 16). Sêniores: ≥5 anos e ≥1 ano em cargo sênior; juniores: ≤1 ano (p. 4). Três fases qualitativas (p. 3–7):
  - F1: 5 sêniores — entrevista + ACTA (decompor tarefas e dizer o que delegar à IA) + consenso tipo Delphi para escolher uma tarefa.
  - F2: 10 juniores — tarefa de depuração de 30 min num app React com o Cursor (modo Agent ou Ask), postmortem sem IA, entrevista e survey.
  - F3: outros 5 sêniores — revisão cega do código e do histórico de prompts dos juniores.
  - Análise temática com codificação aberta (p. 7).
- **Construtos e definições:**
  - *Alocação de agência:* "quem detém a autoridade de decisão e quem responde pelas razões em cada etapa da tarefa" (nota 1, p. 4).
  - *Agência:* capacidade de agir guiada por pensamentos e sentimentos internos, e não pelo ambiente (Dennett, 1978; Trafton et al., 2024); *agência profissional:* quando sujeitos "influenciam, fazem escolhas e tomam posição sobre seu trabalho e identidade profissional" (Eteläpelto et al., 2013) (p. 3).
  - *IA generativa vs. agêntica:* a generativa produz conteúdo por prompt e resposta; a agêntica "executa ações de forma autônoma", e o programador principalmente revisa, aprova ou rejeita (p. 2).
- **Níveis e categorias:**
  - A delegação depende da **familiaridade** com a tarefa e o código (Fig. 1, p. 1; seções 4.1.2–4.1.3, p. 8–9).
  - Sêniores: "delegação detalhada e refinamento iterativo" em tarefas familiares; separam desenho de geração de código em tarefas desconhecidas.
  - Juniores: abordagem de restrição (passos pequenos, verificação pesada) no familiar; **oscilam entre dependência excessiva e resistência defensiva** no desconhecido.
  - "Delegação por gosto": delegar o que não se gosta de fazer, como testes (p. 8).
  - Tarefas "chatas" ou de baixo risco delegadas: testes, renomeações, formatação, sintaxe, SQL, documentação (p. 8).
- **Instrumento:**
  - Survey de todas as fases (Fig. 3, p. 8), escalas de 1 (nada confiante) a 5 (muito confiante):
    - **"Confidence in ability to complete coding tasks without GenAI"**;
    - "Confidence in evaluating the output that AI produces for coding";
    - "Confidence in the ability of GenAI to help complete coding";
    - "Does your company actively incentivize or encourage the use of AI tools?"; "Does your company have access to your prompt history?".
  - Juniores responderam antes e depois da tarefa; também NASA-TLX e SMEQ (carga de trabalho) (p. 6).
  - O roteiro completo de entrevista não aparece no texto; o Apêndice A traz só os resultados do ACTA.
- **Achados principais:**
  - A agência é limitada primeiro pelas **políticas da empresa** (ferramentas permitidas, mandatos de uso), antes da preferência individual; 16 de 20 dizem que a empresa incentiva o uso de IA (p. 7–8).
  - **Confiança em programar sem IA caiu nos juniores depois de uma única tarefa com agente:** média de 3,90 para 3,30 (d = 0,71); 6 de 10 baixaram, incluindo os três que se davam nota 5 (p. 8).
  - Juniores relatam síndrome do impostor quando a IA escreve o código: "tem meu nome, mas não faço ideia de por que funciona" (p. 10–11).
  - Dependência exposta quando a ferramenta cai: "Copilot was down... I've become a lot more reliant on AI" (J2, p. 9).
  - Pressão de tempo empurra para mais automação (p. 9, 15).
  - "Permanecer autônomo é ser o autor das próprias razões, não apenas quem aprova as saídas" (p. 15).
- **Limitações:** amostra pequena, só América do Norte; juniores e sêniores fizeram tarefas diferentes; tarefas curtas; retrato do verão de 2025 (p. 16–17).
- **Uso no TCC:**
  - **Item 4.1** (confiança em programar sem IA) e itens 6.x de confiança em avaliar a saída e na ajuda da IA.
  - Item de contexto: a empresa ou instituição incentiva o uso de IA? (perfil).
  - Item sobre familiaridade: a delegação muda quando a tecnologia é desconhecida.
  - Definição de alocação de agência para o referencial teórico.
  - Comparação júnior × sênior reforça o recorte estudantes × profissionais do TCC.
- **Referências a seguir:**
  - Lee et al. (2025), CHI — survey com trabalhadores do conhecimento sobre IA generativa e pensamento crítico (autorrelato de redução de esforço cognitivo e efeitos de confiança). Verificar o questionário.
  - Eteläpelto et al. (2013), *What is agency?* — definição de agência profissional.
  - Sapkota et al. (2025), *Vibe Coding vs. Agentic Coding* — distinção conceitual.

### #448 — Towards an Appropriate Level of Reliance on AI: A Preliminary Reliance-Control Framework

Páginas = página do PDF do arXiv (2604.10530v1).

- **Referência:** Ferino, Hoda, Grundy, Treude. FSE Companion '26 (workshop), 5 páginas. arXiv 2604.10530. Mesmos autores do #312.
- **População e método:** 22 entrevistas semiestruturadas com praticantes de software, em três rodadas (out./2024 a set./2025), vários continentes; teoria fundamentada sociotécnica (STGT) (p. 2). Questionário pré-entrevista com demografia e atitude em relação à IA (Sindermann et al., 2021). Protocolo, roteiro e questionário no pacote suplementar: https://doi.org/10.5281/zenodo.18616305 (p. 2).
- **Construtos e definições:**
  - *Dependência apropriada* (Bo et al., 2025): "depender da IA quando ela está certa e de si mesmo quando não está" (p. 2).
  - Definição ampliada dos autores, *nível apropriado de dependência da IA*: "o quanto se deve depender de ferramentas de IA, abrangendo diferentes níveis de dependência, da autossuficiência à dependência total (automação completa), e diferentes níveis de controle, do autocontrole à perda de controle sobre a IA" (p. 2).
  - *Dependência excessiva:* "confiança ou dependência excessiva em relação ao LLM", com vontade de usá-lo por impulso (Tabela 2, p. 3).
- **Níveis e categorias:** framework em duas dimensões (Fig. 1, p. 3):
  - *Controle* (Tabela 1): autocontrole (consegue resistir ao impulso de usar IA) → tomar o controle → controle equilibrado → entregar o controle à IA → perder o controle (não entende a estrutura do código, o que afeta a depuração).
  - *Dependência* (Tabela 2): autossuficiência → dependência de colegas → dependência apropriada → dependência excessiva → automação total.
  - "Ponto ideal": controle equilibrado + dependência apropriada (ex.: TDD com agente, desenvolvedor supervisionando) (p. 4).
  - Exemplos com ferramentas: modo agente do Cursor em vários arquivos e geração de PR = perda de controle; Claude Code no terminal = controle equilibrado; chat no navegador = tomar o controle (p. 3–4).
  - Os níveis podem variar por tarefa (p. 2).
  - Tabela 3 (p. 5) classifica os 12 tipos de interação de Treude & Gerosa (2025) nas duas dimensões.
- **Instrumento:** nenhuma escala própria. O questionário pré-entrevista está no pacote do Zenodo.
- **Achados principais:** o nível de controle exercido serve para identificar dependência excessiva ou insuficiente. Para iniciantes, recomendam ferramentas que exigem mais controle (p. 4).
- **Limitações:** framework preliminar, ilustrativo, amostra pequena, possível viés do pesquisador (p. 5).
- **Uso no TCC:**
  - Definição de dependência apropriada e excessiva para o referencial teórico.
  - Dimensão de controle justifica o item 2.2 (modos de uso) e os níveis de agente: mostra que agente com edição em vários arquivos significa entregar ou perder o controle.
  - Os cinco níveis de dependência podem virar um item de autoclassificação (validar no piloto).
- **Referências a seguir:**
  - Pacote suplementar no Zenodo — conferir o questionário pré-entrevista.
  - Sindermann et al. (2021), *Assessing the attitude towards artificial intelligence* (ATAI) — escala curta e validada de atitude em relação à IA.
  - Bo, Wan & Anderson (2025), CHI — intervenções para dependência apropriada.
  - Treude & Gerosa (2025) — taxonomia de 12 tipos de interação (também citada no #492).

### #249 — Grasping AI Reliance … through the AIRELI Persona Taxonomy

Páginas = página do PDF da ACM (rodapé 123–134).

- **Referência:** Alakmeh, Anderson, Jackson, Vaz Pereira, Akirmak, Estey, Prikladnicki, van der Hoek, Storey, Fritz. ICPC '26, Rio de Janeiro. DOI 10.1145/3794763.3794804. PDF em `artigos baixados/`. Coautores da PUCRS.
- **População e método:** 21 estudantes de graduação e mestrado (média de 1,4 ano de experiência profissional e 4,6 anos programando) (p. 3). Experimento em laboratório: tarefa 1 (cadastro de usuário em app web com 247 arquivos, frontend e backend) com ou sem ChatGPT; tarefa 2 parecida (login), **todos sem IA**, para medir transferência (p. 3–4). Dados: gravações de tela, logs do ChatGPT, questionários de experiência e de compreensão (desenho da arquitetura + múltipla escolha), análise temática (p. 4–5).
- **Construtos e definições:**
  - *Terceirização (outsourcing):* "deslocamento do trabalho cognitivo de uma etapa da tarefa do desenvolvedor para o assistente de IA" (p. 8).
  - *Dívida de compreensão:* "a distância entre o código que o desenvolvedor consegue produzir com IA e o que ele realmente entende" (p. 2).
  - *Junior Developer AI Fallacy:* supor que ganhos iniciais de produtividade de juniores com IA significam vantagem duradoura (p. 10).
  - Medidas de uso ou autorrelato não captam bem a dependência: uso alto pode conviver com dependência baixa e vice-versa (p. 5).
- **Níveis e categorias:**
  - **Três etapas da tarefa de mudança:** entender o sistema → planejar a mudança → executar (implementar e depurar) (p. 5).
  - **Três perguntas-guia para operacionalizar a dependência** (p. 5): (1) a pessoa consegue entender as partes relevantes do sistema? (2) consegue planejar sem terceirizar o plano à IA? (3) consegue executar, incluindo implementar e depurar?
  - **Três personas** (Tabela 2, p. 7):
    - *Autossuficiente:* entende, planeja e executa sem IA; IA como aceleração.
    - *Condicionado à compreensão:* entende e planeja sem IA; usa IA para executar; verifica antes de adotar.
    - *Guiado pela IA:* a IA conduz as três etapas; verificação rasa.
  - Nove características (Tabela 1, p. 7), entre elas *Instant AI Developer* (delega imediatamente, sem entender antes) e *AI Withdrawal Frustration* (frustração quando a IA não está disponível).
- **Instrumento:** questionário de experiência após cada tarefa: dificuldade percebida (Likert 5), esforço mental (escala Paas, item único), **confiança para continuar trabalhando no mesmo código** (Likert 5) e uma pergunta aberta sobre dificuldades (p. 4). Questionário de compreensão: desenho da arquitetura com rubrica de 4 pontos + múltipla escolha K-Prim. Tudo no pacote de replicação: https://aireli.hasel.dev (p. 2).
- **Achados principais:**
  - Comparando grupo com IA e sem IA no agregado, quase não houve diferença; pelas personas, as diferenças aparecem (p. 6).
  - Guiados pela IA (n = 8): 4 de 5 terminaram a tarefa com IA, **nenhum terminou sem IA**; compreensão 0,36, cerca de metade dos outros grupos; menor confiança (1,88 de 5) (p. 6–7).
  - Condicionados à compreensão (n = 10): boa compreensão (0,76), mas dificuldade na execução (p. 7).
  - Autossuficientes (n = 3): únicos a terminar a tarefa sem IA; maior confiança (4,67) (p. 8).
  - Delegar de imediato, sem antes entender o sistema, foi o sinal mais forte de dependência excessiva (p. 8).
  - Muitos participantes "já internalizaram a IA no fluxo de trabalho e não conseguem prosseguir sem ela" (p. 9).
- **Limitações:** só estudantes; uma tarefa e uma stack; só ChatGPT, sem autocomplete nem agente; uma sessão, sem efeito de longo prazo (p. 10).
- **Uso no TCC:**
  - **Item 2.4 reformulado:** quem faz cada etapa (entender, planejar, executar, verificar) quando há IA disponível.
  - Item sobre começar pela IA antes de entender o problema (característica *Instant AI Developer*).
  - Item sobre frustração ou bloqueio quando a IA não está disponível (*AI Withdrawal Frustration*), para o bloco 4.
  - Argumento para a limitação do método: autorrelato de uso não equivale a dependência (p. 5).
- **Referências a seguir:**
  - Pacote de replicação (aireli.hasel.dev) — questionários completos.
  - Parasuraman, Sheridan & Wickens (2000) e Endsley & Kiris (1995) — níveis de automação e efeito *out-of-the-loop*.
  - Barke, James & Polikarpova (2023), *Grounded Copilot* — modos de aceleração e exploração.

### #492 — Whose Code Is It? How AI Autonomy Reshapes Ownership, Responsibility, and Disclosure

Páginas = página do PDF (o PDF da ACM numera 393–415 no rodapé).

- **Referência:** Seo, Deldari, Mentis. IUI '26 (Paphos, Chipre), 2026. DOI 10.1145/3742413.3789121. PDF em `artigos baixados/`.
- **População e método:** 30 estudantes de computação da Drexel (graduação, mestrado e doutorado), com cerca de 18 meses de estágio obrigatório; os autores os tratam como proxy de devs em início de carreira (p. 3). Experimento intrassujeitos: cada participante fez 3 problemas do LeetCode (15 min cada) no Replit, um em cada nível de autonomia, com contrabalanceamento (p. 3–4). Questionários após cada tarefa (p. 4–5).
- **Construtos e definições:**
  - *Nível de autonomia da IA:* "o grau relativo de contribuição da IA" nas três condições; os autores admitem que todas mantêm controle humano substancial (p. 3).
  - *Propriedade psicológica:* "sentimento subjetivo de que um objeto é 'seu'" (Pierce et al., 2001), com cinco dimensões: posse, controle, identidade, responsabilidade e territorialidade (Poretski et al., 2021; Avey et al., 2009) (p. 2).
  - *Atribuição:* a quem a pessoa atribui a posse e a responsabilidade do código, num espectro humano → compartilhado → IA (p. 3).
- **Níveis e categorias:** Tabela 1 (p. 4), baseada em Treude & Gerosa (2025), e mapeada aos níveis 3–5 de Parasuraman et al. (2000):
  - *Baixo:* autocomplete; a pessoa escreve quase tudo.
  - *Médio:* seleção; a pessoa escreve e pede à IA para completar ou melhorar trechos selecionados.
  - *Alto:* conversa; a pessoa descreve a tarefa e recebe a solução completa.
  - Não cobre agentes que editam arquivos ou executam código — os autores dizem que as três condições ficam "na faixa inferior do espectro de automação" (p. 3).
- **Instrumento:**
  - Pré-questionário (Apêndice A, p. 17–18). **Q10** mede o jeito típico de trabalhar, de "trabalho sozinho sem IA" a "dependo principalmente da IA" (5 opções). Q8 nível em Python, Q11 familiaridade, Q12 ferramentas, Q13 frequência.
  - Propriedade psicológica: 19 itens, Likert 1–5, adaptados de Poretski et al. (2021) (Apêndice C.1, p. 20).
  - Atribuição de posse e de responsabilidade: 4 itens cada, escala categórica de 5 pontos de "Totalmente MEU" a "Totalmente da IA" (Fig. 11 e 12, p. 21).
  - Divulgação profissional: 4 itens, Likert 1–5 (Fig. 13, p. 21).
  - Alfa de Cronbach entre 0,79 e 0,96 (p. 5).
- **Achados principais:**
  - Posse cai a cada aumento de autonomia; identidade só cai no nível alto; responsabilidade cai do baixo para o médio e estabiliza (p. 6, 12).
  - Controle não muda: a pessoa continua achando que tem a palavra final mesmo quando a IA escreve tudo. Os autores alertam para um possível "vão de supervisão" (p. 12).
  - Atribuição de responsabilidade passa de 75% centrada no humano (baixo) para 28% (alto); a IA passa a ser vista como mais responsável que a pessoa entre o médio e o alto (p. 8–9, 13).
  - Responsabilidade profissional declarada (assumir problemas em produção) fica estável (p. 13).
- **Limitações:** só estudantes; tarefas curtas e algorítmicas; 29–30 participantes; nível de autonomia confundido com o tipo de interface; autorrelato com tela compartilhada (p. 14).
- **Uso no TCC:**
  - Base para o item 2.2 (níveis de delegação) e para o item 2.1 (adaptação da Q10).
  - Argumento de lacuna: o estudo para no nível "conversa" e não testa agentes, nem profissionais, nem autonomia sem IA.
  - Itens de atribuição de responsabilidade como medida opcional (6.7, 6.8).
- **Referências a seguir:** Parasuraman, Sheridan & Wickens (2000), níveis de automação; Treude & Gerosa (2025), taxonomia de interação humano-IA em ES; Poretski et al. (2021), escala de propriedade psicológica.

### #118 — Code with Me or for Me? How Increasing AI Automation Transforms Developer Workflows

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2507.08149v2).

- **Referência:** Chen, Talwalkar, Brennan, Neubig (Carnegie Mellon e All Hands AI). CHI '26. arXiv 2507.08149. Citado no #336 como "Chen et al.".
- **População e método:** 20 estudantes que usam GitHub Copilot toda semana e nunca usaram agentes (60% com 3–5 anos de experiência profissional) (p. 5). Estudo controlado intrassujeitos, abr.–mai./2025: cada participante resolveu tarefas do mesmo tipo com o Copilot e com o agente OpenHands, 40 min em cada (p. 7–8). Três tipos de tarefa: pesquisa e análise de dados, adicionar funcionalidade, corrigir bug em repositório real (p. 7).
- **Construtos e definições:**
  - *Copilot:* ferramentas "que ajudam o desenvolvedor mas não estão no comando"; oferecem autocomplete e chat e "exigem entrada contínua do desenvolvedor para avançar" (p. 1, 3).
  - *Agente:* sistema baseado em LLM "com capacidade de usar ferramentas, executar comandos, observar o retorno do ambiente e planejar ações futuras"; em engenharia de software, "pode executar de forma autônoma o mesmo conjunto de ações que um desenvolvedor humano, a partir de uma descrição em linguagem natural" (p. 4).
  - Espectro (Fig. 1, p. 2): só humano → humano + copilot ("a IA programa **com** o desenvolvedor") → humano + agente ("a IA programa **para** o desenvolvedor").
- **Níveis e categorias:** etapas do fluxo de trabalho: implementar, configurar o ambiente, depurar (Fig. 5, p. 12). Com o agente, as três passam a ser conduzidas pela IA; o esforço humano vira supervisão na depuração (p. 12–13).
- **Instrumento:** questionário pós-tarefa com 6 afirmações comparativas, Likert 1–5 (Tabela 2, p. 10; Apêndice C, p. 27): conseguir fazer mais rápido; **conseguir fazer tarefas novas**; menos carga cognitiva; mais no fluxo; satisfação; **entender melhor as saídas**. Mais 2 sobre uso futuro (Tabela 3, p. 13).
- **Achados principais:**
  - Com o agente, 35% mais tarefas corretas e metade do esforço do usuário (p. 9–10).
  - O item mais forte: o agente permitiu fazer **tarefas que não conseguiriam fazer antes** (média 4,25 de 5) (p. 11).
  - Mas 55% entenderam melhor as saídas do Copilot que as do agente: "OpenHands felt a little hard to control", gerações "seemed kind of hidden" (p. 11).
  - O agente foi visto como mais competente que programadores humanos, mas a maioria ainda preferiria usar o Copilot (p. 13).
  - O papel do desenvolvedor muda para "gerencial": supervisionar, dirigir e corrigir o trabalho do agente (p. 15).
- **Limitações:** só estudantes, nenhum com experiência em agentes; poucas tarefas, já definidas (sem planejamento); um copilot e um agente (p. 15).
- **Uso no TCC:**
  - **Definições de copilot e de agente** para o referencial teórico e para separar os níveis do item 2.2.
  - Etapa "configurar ambiente / executar comandos" como tarefa delegável (bloco 3).
  - Item sobre entender o que o agente fez.
  - Item sobre conseguir fazer com IA o que não conseguiria sozinho — contraponto ao item 4.1.
- **Referências a seguir:** Mozannar et al. (2024), taxonomia CUPS de atividades com autocomplete; Barke et al. (2023), aceleração × exploração.

### #336 — Programming by Chat: A Large-Scale Behavioral Analysis of 11,579 Real-World AI-Assisted IDE Sessions

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2604.00436v2).

- **Referência:** Tang, Chen, Fang, Xu, Dhakal, Shi, McMillan, Huang, Li (Notre Dame e Vanderbilt). ASE '26. DOI 10.1145/3832783.3834377.
- **População e método:** 74.998 mensagens de 899 desenvolvedores em 11.579 sessões de chat do Cursor e do GitHub Copilot, set./2024 a mar./2026, exportadas pelo SpecStory em repositórios públicos (p. 3–4). 67% dos repositórios têm um único contribuidor; maioria de projetos pessoais (p. 4). **Sessões de agentes de terminal (Claude Code) foram excluídas** por serem "um paradigma diferente" (p. 4). Taxonomia criada por codificação abdutiva e aplicada por um classificador LLM (F1 = 0,80); clustering de sessões (p. 4–6).
- **Construtos e definições:** *programação conversacional em IDE* — o desenvolvedor expressa intenção e conduz iterativamente as saídas da IA em vez de escrever o código (p. 1). Vibe coding como forma extrema: aceitar código sem ler os diffs e colar erros sem diagnosticar (p. 3).
- **Níveis e categorias:**
  - **Taxonomia de intenções** (Tabela 1, p. 5), 7 categorias e 20 subcategorias, com % das mensagens:
    1. Escrever código — 34,5% (novo 5,9%; modificação iterativa 24,8%; correção de rumo 7,2%);
    2. Relatar falha — 24,0% (colar log; descrever sintoma; "ainda não funciona");
    3. Perguntar — 19,2% (planejar e consultar; entender o projeto; conhecimento geral);
    4. Delegar operações — 16,5% (documentação; comandos e ferramentas);
    5. Especificar contexto — 14,1% (injetar informação; **especificar comportamento**: negociar autonomia e limites);
    6. Controlar o fluxo — 11,5% ("continue", "fix it", confirmação);
    7. Validar — 4,0% (pedir revisão de código; pedir para rodar e checar).
  - **Seis perfis de sessão** (p. 8–9): planejamento e compreensão (15,8%); depuração guiada por falhas (19,9%); refinamento iterativo (23,8%); **delegação por continuação** (9,5%: define a tarefa e as restrições e depois só diz "continue" — parecido com vibe coding); codesenvolvimento estendido (18,4%); operações de ferramentas (12,6%).
- **Instrumento:** nenhum questionário (dados de comportamento). Codebook completo no pacote de replicação (Zenodo 10.5281/zenodo.19248043).
- **Achados principais:**
  - **Especificação progressiva:** pedidos de código novo são raros; a maioria refina saídas parciais (p. 7).
  - **Redistribuição do trabalho cognitivo:** os desenvolvedores relatam sintomas em vez de diagnosticar, perguntam sobre o comportamento do sistema em vez de ler o código, e delegam a validação — "o assistente pode se tornar o único juiz tanto do que o código faz quanto de se ele está correto" (p. 7, 11).
  - **Gestão ativa da colaboração:** criam documentos de plano (TODO.md, PROGRESS.md) e impõem restrições ("só analise, não modifique o código"; "se encontrar um erro, pare e me pergunte") ou delegam abertamente ("você decide") (p. 8).
- **Limitações:** quem publica histórico de chat no GitHub (adotantes precoces, projetos pessoais); sem agentes de terminal; mede intenções expressas, não resultado (p. 10).
- **Uso no TCC:**
  - **Taxonomia para enxugar o bloco 3** (7 categorias reais no lugar de 14 tarefas).
  - Confirma as etapas do item 2.4 com dados reais: diagnóstico, compreensão e validação são delegados.
  - **Item novo de controle:** uso de restrições explícitas, arquivos de regras e planos para limitar o agente.
  - O perfil "delegação por continuação" dá base empírica ao nível mais alto do item 2.2.
  - Lacuna: exclui agentes de terminal e diz que comparar fluxos conversacionais e agênticos "pode esclarecer como o aumento da autonomia da IA afeta a interação" (p. 11).
- **Referências a seguir:** Chou et al. (2025) — vibe coding entre delegação quase total e colaboração com inspeção (provavelmente o #103 da triagem); Kumar et al. — colaboração incremental vs. delegação de uma vez; trabalhos sobre arquivos de contexto para agentes (Cursor rules, CLAUDE.md).

## Bloco B — Tipos de tarefa

### #317 — On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2509.14745v3).

- **Referência:** Watanabe, Li, Kashiwa, Reid, Iida, Hassan (NAIST e Queen's University). ACM TOSEM, aceito em 2026. Pacote de replicação: github.com/mmikuu/OnTheUseOfAgenticCoding.
- **População e método:** 567 PRs criados com o Claude Code (marcados com "Generated with Claude Code") em 157 projetos open source com 10 ou mais estrelas, de fev. a abr./2025, comparados com 567 PRs humanos do mesmo autor e do mesmo repositório (p. 5). Classificação manual do propósito numa amostra de 213 PRs de agente e 221 humanos, com o esquema de Zeng et al.: fix, feat, refactor, style, perf, docs, test, ci, build, chore; um PR pode ter mais de um rótulo (p. 6). Análise de aceitação, motivos de rejeição e revisões feitas por humanos (p. 9–16).
- **Construtos e definições:** *agentic coding* — "uso de agentes de IA autônomos para gerar, modificar e submeter código" (p. 1). Ao contrário do fluxo baseado em prompts, em que o desenvolvedor guia a IA passo a passo, o agente "planeja, executa, testa e itera" com mínima intervenção humana (p. 2). Capacidades do Claude Code: editar arquivos e corrigir bugs, buscar documentação, responder sobre arquitetura, executar testes e comandos, operar o git e abrir PRs (p. 3).
- **Níveis e categorias:** propósitos dos PRs (Tabela 1, p. 6), agente × humano:
  - corrigir bugs: 31,0% × 30,8%;
  - nova funcionalidade: 26,8% × 27,6%;
  - refatorar: 24,9% × 14,9%;
  - documentação: 22,1% × 14,0%;
  - testes: 18,8% × 4,5%;
  - estilo: 7,5% × 1,8%; desempenho: 5,2% × 1,4%;
  - manutenção do projeto (CI, dependências, chores) é proporcionalmente mais frequente nos PRs humanos (p. 9).
- **Instrumento:** nenhum questionário (análise de artefatos do GitHub).
- **Achados principais:**
  - **O que se delega ao agente:** além de bugs e funcionalidades, os desenvolvedores usam o agente principalmente para tarefas "tediosas e baseadas em regras": testes, refatoração, documentação e estilo (p. 7, 9). Quase 40% dos PRs de agente misturam várias tarefas (p. 17).
  - **Aceitação:** 83,8% dos PRs de agente são aceitos, contra 91,0% dos humanos. A maioria das rejeições vem do contexto do projeto (outra pessoa já resolveu, PR grande demais), não de falha do código (p. 12). Houve PR fechado por falta de confiança na correção do código gerado (p. 11).
  - **Supervisão humana:** 54,9% dos PRs aceitos entram sem alteração; os outros 45,1% precisam de revisão humana, sobretudo correção de bugs (47,7%), documentação (29,0%), refatoração (27,1%) e estilo (23,4%). Os revisores também acrescentam testes que o agente omitiu (p. 13, 16).
  - **Recomendação aos desenvolvedores:** manter um arquivo de regras (ex.: CLAUDE.md) com estilo, princípios de design e restrições de arquitetura, e dar ao agente tarefas pequenas e autocontidas (p. 17–18).
- **Limitações:** só PRs marcados explicitamente (não capta fluxos híbridos); só o Claude Code; fase inicial de "entusiasmo" com a ferramenta; mede aceitação, não qualidade de longo prazo (p. 20–21). Não estuda a pessoa: não há dado sobre experiência, autonomia ou percepção.
- **Uso no TCC:**
  - **Valida as tarefas do bloco 3:** todas as categorias do #317 estão cobertas — corrigir (3.6), funcionalidade (3.4), refatorar e estilo (3.5), documentação (3.9), testes (3.7), build e dependências (3.8). Não pede tarefa nova.
  - **Hipótese para a análise:** espera-se mais delegação ao agente em testes, documentação e refatoração do que em entender o problema e planejar.
  - Sustenta o subitem 2.7(b) (arquivos de regras) e o item 2.3 (parte do código mantida sem alteração).
  - Exemplo concreto do nível 5 do item 2.2: o agente "abre PR" sozinho.
  - **Lacuna:** estuda artefatos, não pessoas; os próprios autores pedem estudos com entrevistas ou métodos mistos sobre confiança e ceticismo (p. 17).
- **Referências a seguir:** Tufano et al. — 45 categorias de uso do ChatGPT em commits, PRs e issues (p. 2); Zeng et al. — esquema de classificação de propósito de commits; Hassan et al. — "Software Engineering 3.0" (p. 19).

### #93 — Beyond the Hype: The Efficiency-Throughput Gap with GitHub Copilot

Leitura dirigida (complementar). Páginas = páginas da revista (Communications of the ACM, v. 69, n. 10, out. 2026, p. 68–77).

- **Referência:** LIU, F.; MCKINNON, T. Beyond the Hype: The Efficiency-Throughput Gap with GitHub Copilot. *Communications of the ACM*, v. 69, n. 10, p. 68–77, out. 2026. DOI: 10.1145/3797488.
- **População e método:** estudo de campo na Okta (empresa de software dos EUA) durante a implantação do GitHub Copilot (autocompletar e chat). Survey no Qualtrics, cerca de 5 minutos (p. 71), enviado a 261 engenheiros com licença; 97 respostas, 95 vinculadas por e-mail às métricas do Copilot e de engenharia (PRs, linhas de código), 74 completas para a comparação antes × depois (abr.–jun. × set.–nov. 2024). Testes pareados não paramétricos (Wilcoxon, teste do sinal).
- **Construtos e definições:**
  - *Efficiency-throughput gap*: ganho de eficiência individual (mesmo trabalho em menos tempo) que não vira aumento de produção da organização (p. 68, 75).
  - *Organizational Ohm's Law*: produtividade proporcional ao "potencial" (motivação e habilidade) e inversa à "resistência" (tempo gasto fora de codificar e testar) (p. 70).
- **Níveis e categorias:** alocação de tempo semanal em 10 categorias (codificar, testar, documentar, comunicação, troca de contexto, esperar decisões, processos de engenharia e da empresa, ineficiência de infraestrutura); utilidade do Copilot por tipo de tarefa, de código simples a complexo (Fig. 4a, p. 74).
- **Instrumento:** survey com antes × depois retrospectivo no mesmo questionário (motivação, habilidade, qualidade do código, frequência de testes em Likert), frequência de uso ("How often have you used GitHub Copilot recently?"), áreas de utilidade, motivos para não usar e comentários abertos (p. 71; exemplo na Fig. A1 do apêndice).
- **Achados principais:**
  - **Uso relatado × uso medido:** correlação moderada a forte (Spearman ρ = 0,44; Pearson r = 0,48; p < 0,001) (p. 72). Os respondentes usavam o Copilot mais que o conjunto dos licenciados, o que deixa os resultados otimistas.
  - **Percepção sobe, produção não:** motivação e **habilidade percebida** aumentaram com efeito muito grande (r bisserial = 0,95 e 1,00; habilidade de 3,87 para 4,20) e as horas semanais caíram de 44,8 para 40,8. Mas número de PRs e linhas de código não mudaram de forma significativa; só o número de revisões de PR subiu (p. 73).
  - **Por tipo de tarefa:** o Copilot foi considerado mais útil para código repetitivo (boilerplate), modelos de função, consultas, arquivos de configuração e testes; menos para componentes de front-end e back-end, lógica complexa e algoritmos (p. 74). As maiores reduções de tempo relatadas foram em codificar e testar (p. 72).
  - **Motivos para não usar:** dúvidas sobre a precisão do Copilot e falta de tempo e de conhecimento para usá-lo; também "prefiro escrever código sem o Copilot" (Fig. 4b, p. 74).
  - **Experiência:** júniores gastam 50–70% do tempo codificando e testando; sêniores, menos de 30% (p. 72–73).
- **Uso no TCC:**
  - **Validade do autorrelato de frequência:** terceira evidência de correlação moderada entre uso relatado e medido (ρ = 0,44), junto com o #334 (ρ = 0,37) e o #550 (τ = 0,35). Reforça o item 1.4 e a decisão de perguntar sobre comportamentos.
  - **Item 5.3:** a "habilidade" percebida subiu muito sem mudança na produção, e o estudo não separa habilidade com IA de habilidade sem IA. No 5.3, a pergunta "sua habilidade de..." fica ambígua; deixar explícito que é **sem IA**.
  - **Hipótese para o bloco 3:** mais delegação em código repetitivo, configuração e testes do que em lógica complexa e planejamento — coerente com o #317.
  - **Bloco 7:** a diferença de rotina entre júniores e sêniores reforça usar a experiência (7.1–7.3) como variável de controle.
  - **Lacuna:** só autocompletar e chat; os autores dizem que capacidades mais avançadas e integradas ao fluxo de trabalho "merecem investigação separada" e pedem estudos longitudinais (p. 77). Também não mede autonomia nem habilidade sem IA.
- **Referências a seguir:** Peng et al. (2023), arXiv 2302.06590 — experimento controlado com Copilot, benefício maior para menos experientes; Ziegler et al. (2024), CACM 67(3) — produtividade percebida com Copilot.

### #334 — Product Manager Practices for Delegating Work to Generative AI

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2510.02504v1).

- **Referência:** Ulloa, Butler, Haniyur, Miller, Amos, Sarkar, Storey (Northwestern, CMU, UVic, Microsoft). arXiv 2510.02504, out./2025. Subtítulo: "Accountability must not be delegated to non-human actors".
- **População e método:** métodos mistos na Microsoft, abr. a jun./2025 (p. 2–3): survey com 885 gerentes de produto (PMs), com 17% de resposta e média de 13 minutos; telemetria de 731 deles; 15 entrevistas. O survey tinha versões diferentes para contribuidores individuais (23 perguntas em 4 blocos) e para gestores (19 perguntas) (p. 3). Empresa que incentiva fortemente o uso de IA.
- **Construtos e definições:**
  - **Delegação × uso** (p. 2): delegar é decidir "transferir direitos e responsabilidades pela execução de uma tarefa ou decisão e pelos resultados associados" a um sistema de IA, **antes** do uso; usar é aplicar a IA depois dessa decisão. A definição é de Strunk et al. (2024), revisão sistemática sobre delegação a agentes.
  - **Responsabilização (*accountability*):** mesmo delegando a execução, a pessoa continua respondendo pelo resultado — "agora a IA é responsável, mas eu continuo responsabilizável" (P547, p. 6).
- **Níveis e categorias:** **Selective Delegation Framework** (Fig. 1, p. 4; p. 6–8). Três valores orientam a decisão de delegar, em três níveis (individual, time, organização):
  1. **Identidade:** tarefas centrais para a identidade profissional são menos delegadas ("se a IA escreve, não são mais minhas palavras", P40i);
  2. **Responsabilização:** tarefas de alto impacto são menos delegadas, ou só quando dá para verificar rápido (P805);
  3. **Dinâmicas pessoais e sociais:** satisfação ou incômodo ao delegar; normas do time ("há pessoas anti-IA no meu time, isso me desencoraja", P613); pressão e incentivo da organização.
- **Instrumento:** survey disponível em link (nota 1, p. 3; o link não aparece no PDF). Itens Likert citados: "Usar IA generativa frequentemente me economiza tempo"; confiança; melhora da qualidade; preocupação ética; IA como ferramenta × como parceira (p. 5–6). Pergunta de frequência validada com telemetria (p. 3–4).
- **Achados principais:**
  - **Autorrelato × telemetria:** a frequência de uso relatada se correlaciona de forma **moderada** com o uso real (Spearman 0,37) (p. 4). Complementa o #196: o autorrelato de frequência tem alguma validade, mas é impreciso.
  - 62% usam IA diariamente; 81% dizem que ela economiza tempo; 72%, que melhora a qualidade; mas 56% dizem que o esforço não diminuiu (p. 4–6).
  - **Medo de perda de habilidade:** "PMs deixando de construir o julgamento de produto e as habilidades centrais" (P329, p. 7); receio de complacência e de colegas que usam IA sem revisar (P128, p. 7).
  - **Fronteira de papéis:** com IA, PMs fazem tarefas de desenvolvedor que "não conseguiriam fazer sozinhos" (P187: consultas SQL) (p. 9). Mesmo fenômeno do item 4.5.
  - **Lições do piloto do survey:** colocar os dados demográficos no fim para dar destaque às perguntas centrais; agrupar os itens Likert em blocos (p. 3).
- **Limitações:** uma única empresa, que incentiva fortemente o uso de IA; PMs, não desenvolvedores; viés de autorrelato (p. 10).
- **Uso no TCC:**
  - **Definição de delegação** para o referencial teórico: decisão anterior ao uso de transferir execução e responsabilidade. Separa "o que se delega" (blocos 2 e 3) de "quanto se usa" (item 1.4).
  - **Motivos para não delegar:** identidade, responsabilização e normas sociais podem virar um item do bloco 2.
  - **Dois dados metodológicos para o TCC:** o survey levou 13 minutos, parecido com a estimativa do nosso questionário; e a correlação de 0,37 entre uso relatado e telemetria entra na seção de limitações, junto com o #196.
  - Reforça o item 7.5 (política da organização) e acrescenta as normas do time ou da turma.
- **Referências a seguir:** Strunk et al. (2024) — fatores da delegação a agentes (fonte da definição); Miller et al. (2025) — fatores individuais e de time que levam desenvolvedores a usar IA (arXiv 2507.21280); Butler et al. (2025) — ensaio randomizado com diário (ICSE-SEIP), já citado no #466; Tankelevitch et al. (2024) — demandas metacognitivas da IA generativa.

## Bloco C — Autonomia, autoconfiança, dependência e instrumentos

### #466 — Usage, Effects and Requirements for AI Coding Assistants in the Enterprise

Páginas = página do PDF do arXiv (2601.20112v1).

- **Referência:** Vukovic, Pan, Ho, Krishna, Pavuluri, Merler (IBM Research). LLM4Code @ ICSE 2026. arXiv 2601.20112.
- **População e método:** (1) revisão de 35 surveys com usuários de assistentes de IA (2023–2025), extraídos com ajuda do Gemini e do Claude e verificados manualmente (p. 2); (2) survey próprio com 57 funcionários de uma empresa de tecnologia, 25 perguntas, maio de 2025 (p. 4). 42% com mais de 20 anos de experiência; 26% com menos de 5 (p. 4).
- **Construtos e definições:** não define construtos formalmente; trabalha com uso, produtividade percebida e requisitos.
- **Níveis e categorias:**
  - Tarefas mais estudadas nos 35 surveys: geração de código, geração de testes, depuração e explicação de código (Fig. 2b, p. 3).
  - Tipos de ajuda (Apêndice A.2(6), p. 9): geração de código, testes, explicação, refatoração, autocomplete, chat, correção de bug, nova funcionalidade, automação, descoberta de conhecimento, tradução, modernização.
- **Instrumento:** questionário completo no Apêndice A (p. 9). Itens úteis:
  - A.2(3) frequência de uso; A.2(6) tipo de ajuda; **A.2(7) fração do código gerado que mantém (0–100%)**.
  - **A.2(15) como o processo mudou** (aberta) e **A.2(16) impacto de parar de usar IA** (aberta).
  - Perguntas criadas pelos autores, sem validação.
- **Achados principais:**
  - 88% percebem ganho de produtividade; 44 de 57 relatam ao menos 25% (p. 5).
  - A maioria mantém entre 25% e 50% do código gerado (p. 5).
  - Lacunas apontadas na revisão: estudos curtos, coortes homogêneas, nenhum compara grupos, e **"ausência notável de análise de fluxos agênticos"** (p. 3).
- **Limitações:** uma única empresa; amostra pequena; perguntas não validadas; revisão feita com apoio de LLMs.
- **Uso no TCC:**
  - Itens 7.1, 1.2, 1.4, 2.3, 4.x e 5.1 do questionário.
  - **Lacuna:** a revisão confirma que faltam estudos sobre agentes e comparações entre grupos (p. 3) — exatamente o recorte do TCC.
- **Referências a seguir** (do mapa dos 35 surveys, p. 11–13):
  - Butler et al. (2024), *Dear Diary* — estudo de diário com 106 devs sobre mudança de crenças e autopercepção.
  - Sergeyuk et al. (2025), IST — survey com 481 devs; tarefas que querem delegar.
  - Liang, Yang & Myers (2024), ICSE — survey com 410 devs sobre usabilidade e controle.
  - Sabouri et al. (2025), ICSE — definições e fatores de confiança.
  - Khati et al. (2025) — confiança varia por tarefa.
  - Crowston & Bolici (2025) — desqualificação e requalificação com IA.
  - Prather et al. (2024), ICER — *The Widening Gap*: benefícios e danos para iniciantes.

### #536 — Evolution of Programmers' Trust in Generative AI Programming Assistants

Páginas = página do PDF do arXiv (2509.13253v1).

- **Referência:** Shah, Rexin, Tomson, Porter, Griswold, Soosai Raj. Koli Calling '25. arXiv 2509.13253.
- **População e método:** 71 estudantes dos últimos anos de computação (UC San Diego), disciplina de desenvolvimento em código legado (IDLE, ~23,5 mil linhas). Três medições: antes e depois de uma aula sobre Copilot e depois de um projeto de 10 dias com Copilot (p. 2, 4–5). Teste t pareado e análise temática das respostas abertas (p. 6).
- **Construtos e definições:**
  - *Confiança* como atitude (não comportamento), formada segundo o modelo MATCH (Liao & Sundar, 2022): atributos de confiabilidade → affordances → julgamentos de confiança (p. 2–3).
  - *Excesso e falta de confiança:* quem confia demais depende demais da ferramenta; quem confia de menos deixa de usá-la (p. 1).
  - Diferencia julgamento sistemático (avaliar a saída com cuidado) de heurístico (atalhos, mais sujeito a erro) (p. 2–3).
- **Níveis e categorias:** três formas de medir confiança na literatura: escala, respostas abertas e taxa de aceitação de sugestões (p. 4).
- **Instrumento:**
  - **Escala de confiança de 6 itens** (Tabela 2, p. 6), Likert 1–5, de Amoozadeh et al. (2024), adaptada de um questionário de confiança em automação (Körber, 2018).
  - Pergunta de mudança percebida: "Você sentiu que sua confiança mudou desde o início do projeto?" (aumentou / não / diminuiu) + "Por quê?" (p. 5).
- **Achados principais:**
  - A confiança média aumentou, mas depois do projeto mais estudantes relataram queda do que depois da aula (36,6% vs. 16,9%) (p. 7).
  - Tema dominante depois do uso prolongado: **"o Copilot exige um programador competente"** (36,6% das respostas) — precisaram encontrar, entender, depurar ou escrever código à mão quando a ferramenta falhou (p. 8–9).
  - Recomendação 2: garantir que estudantes consigam entender, modificar, depurar e testar código **sem** assistentes (p. 10).
- **Limitações:** confiança só como atitude; um curso, uma base de código, 10 dias; possível efeito de endosso do professor e de priming do próprio questionário (p. 10).
- **Uso no TCC:**
  - Escala de 6 itens para o bloco 6.
  - Achado "exige programador competente" sustenta a relação entre delegação e autonomia sem IA.
  - Pergunta "sua confiança mudou?" é modelo para os itens de mudança percebida (bloco 5).
- **Referências a seguir:**
  - **Amoozadeh et al. (2024)**, *Trust in Generative AI among Students: An Exploratory Study*, SIGCSE 2024, DOI provável 10.1145/3626252.3630842 (o PDF corta o número; confirmar) — fonte original da escala; conferir como foi adaptada e se há dados de validação.
  - Körber (2018), *Theoretical considerations and development of a questionnaire to measure trust in automation*, DOI 10.31234/osf.io/nfc45 — escala original de confiança em automação.
  - Liao & Sundar (2022), FAccT — modelo MATCH.
  - Perry et al. (2023), CCS — quem usa IA escreve código menos seguro e se sente mais confiante.

### #539 — Eyes on the Code: Mapping Critical Thinking … Student-LLM Coding Interactions

Leitura dirigida (complementar). Páginas = páginas do PDF (anais do CHItaly 2025, 13 p.).

- **Referência:** TAHRI SQALLI, M. Eyes on the Code: Mapping Critical Thinking Through Eye-Tracking for Student-LLM Coding Interactions. In: CHItaly 2025: 16th Biannual Conference of the Italian SIGCHI Chapter. Salerno: ACM, 2025. DOI: 10.1145/3750069.3750397.
- **População e método:** 26 estudantes de Computação e Engenharia (NYU Abu Dhabi): 10 "novatos" (2º e 3º ano) e 16 "experientes" (4º ano e pós-graduação). Cada um resolveu 4 exercícios de Python no Google Colab com o ChatGPT 3.5 aberto ao lado (104 tarefas, 444 interações). Rastreamento ocular (fixações, sacadas, tempo de permanência em cada metade da tela), análise das conversas com PLN, questionário e entrevista depois do experimento (p. 4–6).
- **Construtos e definições:**
  - Pensamento crítico e pensamento algorítmico, pela taxonomia de Bloom (conhecer, compreender, aplicar, analisar, sintetizar, avaliar) (p. 3).
  - Ironia da automação (McCabe et al., 2024): ao automatizar quase todo o código e deixar só os erros para o humano, o programador perde a prática e fica despreparado quando os erros aparecem (p. 2).
- **Níveis e categorias:** temas das conversas com o LLM — formatação de saída (33,8%, o mais frequente e de menor carga cognitiva), padrões de programação, construção da lógica (a maior carga cognitiva), estruturas de dados, depuração (p. 7–8).
- **Instrumento:** questionário e entrevista pós-experimento (formação, ano, experiência e reflexões sobre o uso do ChatGPT). O questionário **não é apresentado** no artigo.
- **Achados principais:**
  - **Confiança na IA × autoconfiança (resumo, p. 1–2):** mais confiança nas respostas do LLM se associou a **menos** pensamento crítico; mais autoconfiança na própria capacidade de programar, a **mais** pensamento crítico e **menos** uso do LLM.
  - **Novatos x experientes:** novatos usaram o ChatGPT para "garantir que a tarefa fosse concluída", terminaram até 5,5 vezes mais rápido e olharam menos para o próprio código (279 × 860 sacadas na IDE). Experientes definiram objetivos, refinaram os prompts e conferiram a resposta com outras fontes (p. 2–3, 7).
  - **Alucinações:** o ChatGPT errou 8 vezes e **só os experientes perceberam** (p. 7, 10).
  - **Da adoção à supervisão:** com experiência, o estudante passa de adotar a resposta diretamente para supervisionar e avaliar o que a IA produz (p. 3, 10).
  - A IA reduz o envolvimento sobretudo em tarefas padronizadas ou de pouca importância, em que o código gerado é aceito passivamente, o que gera "preocupação com dependência continuada e enfraquecimento da solução autônoma de problemas" (p. 3).
- **Qualidade (cautela ao citar):** os resultados do resumo sobre confiança e autoconfiança **não aparecem na seção de resultados** (não há análise do questionário); há inconsistências numéricas (8 alucinações = "3 para experientes e 8 para novatos", p. 7); amostra pequena, uma só instituição, ChatGPT 3.5. Usar só como evidência de apoio, nunca como fonte principal.
- **Uso no TCC:**
  - **Hipótese para a análise:** mais confiança na ferramenta (bloco 6) associada a delegação mais profunda e menos verificação (item 2.4e); mais confiança em programar sem IA (bloco 4) associada a menos delegação. Apoio: este artigo e Lee et al. (2025), em que se baseia.
  - **Comparação entre grupos:** só experientes perceberam erros da IA, o que reforça usar a experiência (itens 7.1–7.3) na análise e comparar estudantes e profissionais.
  - **Referencial:** a ironia da automação (McCabe et al., 2024) ajuda a explicar por que delegar pode reduzir a autonomia.
  - **Lacuna:** só ChatGPT em conversa, sem agentes; o autor pede estudos longitudinais e fora da universidade (p. 10–11).
- **Referências a seguir:** Lee et al. (2025), CHI — "The Impact of Generative AI on Critical Thinking" (survey com 319 trabalhadores do conhecimento; confiança na IA × autoconfiança); já citado no #230 e no #538; Fernandes et al. (2024), arXiv 2409.16708 — "AI Makes You Smarter, But None The Wiser" (desempenho × metacognição); McCabe et al. (2024), "Ironies of Programming Automation".

### #265 — Integrating AI-Assisted Programming Tools into Project-Based Web Development Education

Leitura dirigida (complementar). Páginas = páginas do PDF (anais do EDCS 2026, 8 p.).

- **Referência:** DAO, J. Integrating AI-Assisted Programming Tools into Project-Based Web Development Education: A Dynamic Decay Strategy with Tripartite Collaborative Model. In: EDCS 2026. Zhuhai: ACM, 2026. DOI: 10.1145/3828183.3828429.
- **População e método:** 35 estudantes do 3º e 4º ano de Computação numa disciplina de projeto web (Spring/SSM) de 16 semanas, usando o agente TRAE; grupo de comparação histórico (38 estudantes do ano anterior). Quase-experimento com métodos mistos: notas, escala de autoeficácia antes e depois, logs do TRAE, commits, 12 entrevistas e 32 questionários abertos (p. 4–5).
- **Construtos e definições:**
  - Estratégia de "decaimento dinâmico": a intensidade de ajuda da IA começa alta e cai ao longo do semestre, para forçar o pensamento autônomo (p. 2).
  - "Atrofia intelectual" (Salomon e Perkins, 2005): se a carga cognitiva for totalmente transferida à ferramenta, o aprendiz só domina a ferramenta (p. 2).
  - "Dificuldades desejáveis" (Bjork e Bjork, 2011): retirar a ajuda aos poucos é um desafio que favorece a aprendizagem (p. 2).
- **Níveis e categorias:** três modos de uso do TRAE (Tabela 2, p. 3–4): **A — geração de código** (descreve em linguagem natural e recebe o código; engajamento moderado); **B — explicação em diálogo** (pede explicação de código ou erro; maior aprendizagem); **C — autonomia do agente** (instrução de alto nível e o agente altera vários arquivos; "o mais poderoso, mas o menos transparente", menor aprendizagem e maior risco de dependência).
- **Instrumento:** **escala de autoeficácia em programação adaptada do CPSES** (Ramalingam e Wiedenbeck, 1998): 7 itens, Likert de 7 pontos, α de Cronbach = 0,87 (p. 5). Itens (resumidos na Tabela 4, p. 6): 1. estruturas condicionais; 2. projeto de classes; 3. ler e modificar código; 4. ferramentas de depuração; 5. desenvolver um projeto completo; 6. usar documentação de API; 7. colaboração em equipe. Rubricas de originalidade do código (1 = "copiou a saída da IA" a 5 = "solução original, IA só para depurar ou esclarecer") e de profundidade da reflexão (p. 4).
- **Achados principais:**
  - Notas finais 15,2% maiores que as do grupo histórico (d = 1,33) e autoeficácia maior depois do curso em todos os 7 itens (d de 1,09 a 1,62) (p. 5–6).
  - **Curva em U invertido:** o grupo de uso médio (15–35 interações por semana) teve melhores notas, reflexão e aumento de autoeficácia que os de uso baixo e alto. O grupo de **uso alto** teve **menos originalidade** (3,1 × 4,6 de 5), reflexão mais rasa e só 50% de aprovação na entrevista simulada (88% no uso médio) (Tabela 6, p. 6–7).
  - **Consciência da dependência:** 65,7% citaram o risco de depender demais ("copio e cola e funciona, mas não entendo de verdade"); essa consciência foi mais comum no uso médio (76,5%) que no uso alto (37,5%) (p. 7).
  - Regra criada por uma equipe: "nenhum código entra no branch principal sem que pelo menos um membro consiga explicá-lo" (p. 7).
- **Qualidade (cautela ao citar):** um só autor; grupo de comparação histórico, sem controle concorrente; subgrupos pequenos (10, 17 e 8) para a curva em U, que o próprio autor chama de preliminar; intervenção pedagógica, não uso livre (p. 8).
- **Uso no TCC:**
  - **Bloco 4 (escala de autoeficácia pendente):** mostra que uma versão curta adaptada do CPSES (7 itens) funciona com estudantes (α = 0,87). Candidata a resolver o 4.6–4.n, com a âncora "sem ajuda de IA". Itens 2, 4, 5 e 6 não se sobrepõem ao item 4.2.
  - **Análise:** a relação entre frequência de uso e resultados pode **não ser linear** (U invertido). Além da correlação de Spearman, comparar faixas de frequência do item 1.4.
  - **Limitação:** quem usa muito teve menos consciência da própria dependência (37,5%), coerente com o #538 (superestimar a própria autonomia).
  - **Item 2.2:** os modos A–C são um paralelo direto dos níveis de agente ("agente com autonomia" = modo C, o menos transparente).
  - **Item 4.4:** a regra "só entra código que alguém consiga explicar" é um exemplo concreto do que o 4.4 mede.
  - **Lacuna:** contexto pedagógico controlado, uma disciplina; o autor pede estudos com várias instituições e efeitos de longo prazo (p. 8).
- **Referências a seguir:** Ramalingam e Wiedenbeck (1998), "Development and Validation of Scores on a Computer Programming Self-Efficacy Scale…", *Journal of Educational Computing Research* 19(4), 367–381, DOI 10.2190/C670-Y3C8-LTJ1-CT3P (o #265 cita por engano o *Journal of Engineering Education*; conferido no Crossref); Margulieux et al. (2024), ITiCSE — autorregulação, autoeficácia e medo de falhar no uso de LLMs por iniciantes; Salomon e Perkins (2005) — "atrofia intelectual".

### #158 — Deliverables Are Not Understanding in the AI Era

Leitura dirigida (complementar). Páginas = páginas do PDF (FSE Companion '26, 11 p.).

- **Referência:** JIN, H.; WEN, J.; BI, Z.; HUANG, L.; CHEN, H. Deliverables Are Not Understanding in the AI Era: Reforming Full-Stack Development Education with Continuous Interactive Learning. In: FSE Companion '26. Montreal: ACM, 2026. DOI: 10.1145/3803437.3805794.
- **População e método:** estudo de intervenção em duas disciplinas de desenvolvimento full-stack na Universidade de Sydney (A: graduação, Django; B: pós-graduação, Spring), comparando 2024 (base) com 2025 (redesenho com tarefas semanais, *sprint checks* e perguntas orais a um membro sorteado). Questionário com 47 perguntas (44 centrais), 409 respostas, cerca de 150 nos itens sobre IA; mais avaliação institucional (554) e observações dos tutores (p. 7–9). Questionário e resultados no figshare: 10.6084/m9.figshare.31937322.
- **Construtos e definições:**
  - "Entregável funcionando" ≠ "conhecimento funcionando": a IA permite "conclusão funcional" com pouco raciocínio (p. 1–2).
  - "Ilusão de competência": submissões "que rodam, mas são difíceis de explicar" (p. 3).
  - "Posse comprimida" (*compressed ownership*): mais sistemas funcionando, mas menos domínio dos detalhes de implementação (p. 7).
  - Descarregamento cognitivo (*cognitive offloading*) em fluxos agênticos: o estudante pode "terceirizar" todo o ciclo de desenvolvimento (p. 2).
- **Níveis e categorias:** uso de IA por etapa do ciclo (Q10–Q14): requisitos, código inicial, refatoração, testes e correção de erros, implantação e DevOps (p. 9).
- **Instrumento:** escalas de 5 pontos (concordância e frequência), múltipla escolha e perguntas abertas. Itens relevantes (p. 8–10):
  - Q16 "divido a tarefa em prompts menores"; Q20 "sei quando parar de pedir à IA e passar a programar à mão";
  - Q21 rodar testes no código da IA; Q23 conferir documentação oficial; Q25 rastrear a lógica à mão; Q26 conferir segurança e validação; Q24 comparar respostas de várias IAs;
  - Q35 "às vezes aceito a saída da IA mesmo sem ter certeza"; Q42 "achei que o código da IA estava certo e depois percebi que não";
  - Q44 "depois de usar IA para resolver um problema, consigo explicar por que a solução funciona e os conceitos envolvidos";
  - Q47 (aberta) "a pior falha ou resposta enganosa da IA".
- **Achados principais:**
  - **2024:** 70,1% usavam o ChatGPT como ferramenta principal e 31,3% admitiram aceitar código da IA sem ter certeza de que estava certo. Os sistemas rodavam, mas na apresentação muitos não conseguiam explicar nem localizar o código (p. 2–4).
  - **Notas com e sem IA:** notas altíssimas nos trabalhos e bem mais baixas na prova sem consulta (Fig. 2, p. 4); em 2025, na disciplina A, a média da prova caiu mesmo com os trabalhos subindo (p. 7).
  - **Uso em todo o ciclo:** 73,4% usavam IA para entender requisitos, 65,6% para código inicial, 69,5% para refatoração, 83,1% para testes e erros, 63,0% para implantação (p. 9).
  - **Depois do redesenho:** 75,7% dividem a tarefa em prompts menores, 77,6% sabem quando parar e programar à mão, 75,7% dizem conseguir explicar a solução feita com IA (Q44) (p. 9–10).
  - **Riscos persistentes:** 33,3% aceitam a saída da IA mesmo sem certeza (Q35) e 48,0% já acharam que o código estava certo e depois viram que não (Q42) (p. 9).
  - **Fadiga:** os autores admitem que as 47 perguntas podem ter causado fadiga e respostas desatentas e recomendam instrumentos mais curtos (p. 10).
- **Qualidade:** autorrelato, comparação entre anos (sem controle), respostas parciais por ramificação; mede percepção depois de uma intervenção pedagógica.
- **Uso no TCC:**
  - **Item 4.4:** o Q44 é quase a mesma pergunta; 75,7% concordaram, o que serve de referência para comparar.
  - **Item 6.4:** o Q35 confirma o item (aceitar a saída sem certeza): 33,3% concordaram.
  - **Bloco 3:** as etapas Q10–Q14 batem com os itens 3.1, 3.4, 3.5, 3.6–3.7 e 3.8.
  - **Tamanho do questionário:** alerta direto, com 47 perguntas os autores suspeitam de fadiga; o TCC tem 50. No piloto, observar abandono por bloco e respostas em linha reta.
  - **Limitação:** mais um caso de confiança percebida alta (73% confiantes no conteúdo) com desempenho sem IA mais fraco (prova).
  - **Lacuna:** só estudantes em contexto de disciplina, ferramenta principal de conversa; não compara com profissionais nem mede autonomia sem IA.
- **Referências a seguir:** questionário completo no figshare (10.6084/m9.figshare.31937322) — conferir os itens Q16–Q26 de verificação; Akçapınar e Sidan (2024) — chatbots e plágio em programação.

### #38 — Agents That Teach: Towards Designing Incidental Learning Back into AI-Assisted SD

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2607.06101v1). Artigo curto (4 páginas de texto).

- **Referência:** Mehra, Suri, Tagadinamani, Singi, Kaulgud, Burden (Accenture Labs). ASE 2026, trilha NIER (novas ideias). arXiv 2607.06101.
- **População e método:** **artigo de posição, sem dados empíricos** (p. 5, "Data Availability"). Argumenta a partir da literatura, propõe seis princípios de projeto e apresenta um protótipo (SHIELD), um sistema multiagente no VS Code que observa o raciocínio do Claude Code e oferece microaprendizagem (p. 2–4). A avaliação com usuários fica para trabalhos futuros.
- **Construtos e definições:**
  - **Aprendizagem incidental:** "aquisição não intencional de conhecimento que ocorre como subproduto da resolução de problemas com esforço" (p. 1). Antes, quem programava buscava, lia, comparava alternativas e escrevia uma correção que conseguia justificar, e nesse processo absorvia APIs, decisões de arquitetura e trade-offs. Hoje cola o erro no agente e recebe a correção "sem entender como ou por que ela funciona" (p. 1).
  - **Atrofia de habilidades:** habilidades não praticadas "não ficam apenas adormecidas, mas se deterioram gradualmente" (p. 1). Analogia com GPS, corretor ortográfico e memória (p. 1).
  - **Dívida de conhecimento (*Knowledge Debt*):** análogo da dívida técnica no nível do desenvolvedor; acumula-se quando o agente faz mudanças que a pessoa não entende por completo. Cresce em silêncio e só aparece quando a capacidade independente é necessária, quando reaprender já é caro (p. 1–2). Relaciona-se à dívida de compreensão do #249 e à "dívida epistêmica" (p. 2).
- **Níveis e categorias:** seis princípios para sistemas que devolvam a aprendizagem incidental: contextual, fundamentado no raciocínio do agente, ambiente (sem interromper o fluxo), seletivo, adaptativo à experiência da pessoa e de ciclo fechado (verificar se a pessoa aprendeu) (p. 2–3). Úteis para a discussão, não para o questionário.
- **Instrumento:** nenhum.
- **Achados principais:** nenhum achado próprio. Cita evidências de outros estudos:
  - Shen e Tamkin (2026), estudo controlado: quem usou IA teve nota **17% menor** numa avaliação de compreensão posterior, e quem **delegou totalmente** a escrita do código teve a maior queda na formação de habilidades (p. 1).
  - Evidência emergente de erosão de compreensão conceitual, leitura de código e depuração (Chang et al., 2025; Shen e Tamkin, 2026) (p. 1).
  - A pessoa continua produtiva no curto prazo, mas fica "capaz de construir com IA e cada vez menos capaz de depurar, adaptar ou estender esse trabalho sozinha" (p. 1).
- **Limitações:** sem dados; afirmações apoiadas em literatura de outros domínios e em poucos estudos de programação; autores de uma consultoria que desenvolve o próprio sistema.
- **Uso no TCC:**
  - **Fundamento teórico do problema** (introdução e referencial): aprendizagem incidental, atrofia e dívida de conhecimento explicam **por que** a delegação poderia reduzir a autonomia percebida sem IA. A introdução já cita o #38 nesse sentido; o texto confere com o artigo (p. 1).
  - Reforça o item 4.4 (consigo explicar o que a IA mudou), que é uma medida direta da dívida de conhecimento, e o contraste entre os itens 4.1 e 4.5 ("capaz de construir com IA, mas não sozinho").
  - **Ideia de item:** perguntar se a pessoa ainda aprende com os problemas que resolve usando IA (aprendizagem incidental percebida), no formato do bloco 5.
  - Para a análise: a hipótese de que delegação total se associa a menor autonomia vem de Shen e Tamkin (2026).
- **Referências a seguir:**
  - **Shen e Tamkin (2026), "How AI Impacts Skill Formation", arXiv 2601.20245** — estudo controlado com dados; fonte primária dos 17% e do efeito da delegação total. Forte candidato para o referencial.
  - **Macnamara et al. (2024), "Does using AI assistance accelerate skill decay and hinder skill development without performers' awareness?"**, Cognitive Research 9:46 — perda de habilidade **sem que a pessoa perceba**; reforça a limitação do autorrelato junto com o #196.
  - Gajos e Mamykina (2022), IUI — impacto da assistência de IA na aprendizagem incidental.
  - Tran-Le et al. (2026), AAAI — aprendizagem incidental e estratégias de *cognitive forcing* no ensino de programação.
  - Ahmad (2026) — dívida de compreensão em projetos com IA generativa.

### #196 — Evolving with AI: A Longitudinal Analysis of Developer Logs

Páginas = página do PDF do arXiv (2601.10258v2).

- **Referência:** Sergeyuk, Huang, Karaeva, Serova, Golubev, Ahmed (JetBrains Research e UC Irvine). ICSE '26, Rio de Janeiro. DOI 10.1145/3744916.3787811. arXiv 2601.10258.
- **População e método:** métodos mistos (p. 3–5):
  - Telemetria de IDEs da JetBrains de out./2022 a out./2024 (151,9 milhões de eventos): 400 usuários do AI Assistant e 400 não usuários; modelos lineares mistos de tendência mês a mês.
  - Survey com 62 profissionais (56 desenvolvedores; 22 com 16+ anos de experiência) e 5 entrevistas.
  - Indicadores da telemetria: caracteres digitados (produtividade), sessões de depuração (qualidade), exclusões (edição), colagens externas (reuso), ativações da janela da IDE (troca de contexto).
- **Construtos e definições:** cinco dimensões do fluxo de trabalho — produtividade, qualidade do código, edição, reuso e troca de contexto (p. 2–3). Telemetria e survey **medem construtos diferentes**: a telemetria mostra o que a pessoa faz; o survey mostra o que ela percebe (p. 9–10).
- **Níveis e categorias:** —
- **Instrumento:** survey com 5 perguntas demográficas, 2 Likert de 5 pontos sobre experiência geral e **dependência da IA**, 7 Likert de mudança (de "diminuiu muito" a "aumentou muito") nas cinco dimensões e 1 pergunta aberta (p. 4). Testado com duas revisões de especialistas e cinco aplicações-piloto. Questionário completo no Zenodo: https://doi.org/10.5281/zenodo.18220544.
- **Achados principais:**
  - 61,3% dizem que a dependência da IA aumentou desde que começaram a usar; 14,5% dizem que diminuiu (p. 6).
  - 82,3% percebem aumento de produtividade (p. 6).
  - Nas outras dimensões, cerca de metade diz que **nada mudou**, mas a telemetria mostra mudanças: usuários de IA digitam muito mais (+587 caracteres/mês contra +75), apagam muito mais (+102 contra +7,6), colam mais código externo e trocam mais de janela (p. 6–9).
  - **"A IA redistribui e reorganiza o trabalho de desenvolvimento, muitas vezes de formas que escapam à consciência dos desenvolvedores"** (p. 11).
  - Os autores argumentam que essa distância entre percepção e comportamento vem de limites cognitivos da autoavaliação retrospectiva (Kahneman, 2011) e deve se manter com agentes (p. 10).
- **Limitações:** um único fornecedor de IDE e um único assistente; usuários de outras ferramentas podem ter sido classificados como não usuários; quem adota IA cedo pode ser diferente de quem não adota (autosseleção); associação, não causalidade (p. 10–11).
- **Uso no TCC:**
  - **Limitação central do método:** o questionário mede percepção, e percepção de mudança tende a subestimar a mudança real. Citar ao discutir o bloco 5.
  - Item de mudança na dependência ("desde que começou a usar IA, sua dependência…") e formato "diminuiu muito → aumentou muito" para o bloco 5.
  - Mitigação: preferir perguntas sobre comportamentos concretos e frequências a avaliações globais.
- **Referências a seguir:**
  - Questionário no Zenodo (10.5281/zenodo.18220544).
  - Devanbu, Zimmermann & Bird (2016), *Belief & evidence in empirical software engineering*, ICSE — crença vs. evidência.
  - Becker et al. (2025), METR — devs experientes 19% mais lentos com IA, apesar de acharem que ficaram mais rápidos.

### #538 — Exploring the Design Space of Cognitive Engagement Techniques with AI-Generated Code

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2410.08922v1).

- **Referência:** Kazemitabaar, Huang, Suh, Henley, Grossman (University of Toronto, CMU). IUI 2025. DOI 10.1145/3708359.3712104.
- **População e método:** dois experimentos com estudantes de graduação de uma disciplina de estruturas de dados (p. 7, 12):
  - **Estudo 1:** 82 estudantes, entre sujeitos; pré-teste, treino com IA em 4 tarefas usando 1 de 8 técnicas, questionário e 2 tarefas **sem IA** isomórficas às do treino (p. 7–8).
  - **Estudo 2:** 42 estudantes, intrassujeitos; as 2 melhores técnicas, revisadas, comparadas com a técnica sem engajamento; 6 tarefas de completar código sem IA (p. 12–13).
- **Construtos e definições:**
  - **Ilusão de aprendizagem:** o estudante aceita o código gerado sem entendê-lo e acha que aprendeu, o que prejudica a capacidade de "escrever, modificar ou depurar código de forma independente, sem IA" (p. 1–2, citando Prather et al., 2024).
  - **Engajamento cognitivo** com o código gerado e **IA com fricção** (*friction-induced AI*): exigir esforço da pessoa antes ou durante o uso do código, para preservar a aprendizagem (p. 2, 16).
  - **Autoavaliação metacognitiva:** alinhamento entre a capacidade **percebida** e a capacidade **real** (p. 14).
- **Níveis e categorias:** 7 técnicas de engajamento mais a técnica sem engajamento, variando o momento (antes ou depois de ver o código) e o tipo de esforço (p. 5–7): escrever por cima do código guiado; montar quebra-cabeça de código; verificar e revisar código com erro; pseudocódigo interativo; explicar antes de usar; **conduzir e revelar** (*Lead-and-Reveal*: a pessoa diz o que precisa ser feito em cada passo antes de o código aparecer); rastrear e prever valores.
- **Instrumento:** NASA-TLX bruto (carga de trabalho, 6 dimensões); Likert de 5 pontos para aprendizagem percebida e disposição de usar a técnica; perguntas abertas (p. 8, 10). Capacidade percebida em Likert, comparada com o desempenho real (p. 14). Itens exatos não estão no texto.
- **Achados principais:**
  - **Desempenho sem IA:** com a técnica sem engajamento (só ver o código e a explicação), a nota média nas tarefas sem IA foi a mais baixa, 31,5%. Com *Lead-and-Reveal* foi 58,3%, mas a diferença **não foi significativa** (p. 9). No estudo 2 também não houve diferença significativa (p. 13).
  - **Percepção × realidade:** sem engajamento, a capacidade percebida **não se correlacionou** com a real (ρ = 0,16, n.s.); com *Lead-and-Reveal*, a correlação foi moderada e significativa (ρ = 0,26) (p. 14). Ou seja, quem só recebe o código da IA avalia mal a própria capacidade.
  - Técnicas com mais fricção (revisar código com erro, reescrever por cima) aumentaram frustração e esforço sem ganho de desempenho (p. 9, 11).
- **Limitações:** amostras pequenas por grupo (cerca de 10 por técnica no estudo 1); pouca exposição a cada técnica; só tarefas de algoritmos; só estudantes de uma universidade; efeito de curto prazo (p. 14–15).
- **Uso no TCC:**
  - **Limitação do bloco 4 (importante):** a autonomia percebida pode não corresponder à capacidade real, e o descompasso é maior justamente em quem só recebe o código pronto. Junto com o #196 e Macnamara et al. (2024), sustenta que o TCC mede **percepção** de autonomia, e que essa percepção pode superestimar a capacidade de quem mais delega.
  - **Fundamenta a hipótese:** delegar sem engajamento se associa a pior desempenho sem IA (tendência, não significativa) e a autoavaliação menos precisa.
  - Reforça os itens 2.5 (pedir à IA antes de tentar entender) e 4.4 (conseguir explicar o que a IA mudou), que medem o engajamento com o código gerado.
  - Confere a citação já feita no referencial ("medindo inclusive a capacidade de aplicar os conceitos em tarefas sem assistência").
- **Referências a seguir:** Prather et al. (2024), "The Widening Gap: The Benefits and Harms of Generative AI for Novice Programmers", ICER — ilusão de aprendizagem e diferença entre estudantes que se beneficiam e os que são prejudicados; Bastani et al. — IA com proteções para a aprendizagem no ensino médio; Lau e Guo (2023) — como professores de programação planejam se adaptar à IA.

### #550 — How Do Programming Students Use Generative AI?

Leitura dirigida (complementar). Páginas = página do PDF do arXiv (2501.10091v2).

- **Referência:** Rahe e Maalej (University of Hamburg). Proc. ACM Softw. Eng. 2, FSE 2025, artigo FSE045. DOI 10.1145/3715762.
- **População e método:** duas partes (p. 3–7):
  - avaliação do GPT-3.5 e do GPT-4 em todos os exercícios de uma disciplina introdutória de programação (RQ1);
  - experimento exploratório com **37 estudantes** dessa disciplina, que resolveram um exercício de compreensão e escrita de código com acesso **opcional** a um chatbot parecido com o ChatGPT (GPT-3.5). A tarefa foi escolhida para que o modelo não conseguisse resolvê-la sozinho. Foram registrados prompts, edições, eventos de copiar e colar e submissões (p. 4–5). Antes do exercício, duas perguntas de autoavaliação: dificuldade da disciplina e frequência de uso de IA (p. 9).
- **Construtos e definições:** a RQ3 é quase o construto do TCC: "quanto trabalho os estudantes **delegam** ao ChatGPT e quanto **pensamento autônomo** mantêm" (p. 2). Delegação medida pela semelhança entre o código submetido e o código gerado, e pelo momento em que a pessoa recorre ao chatbot (p. 5, 11–12).
- **Níveis e categorias:** tipos de pedido ao chatbot (Tabela 1, p. 4–5): **gerar código** (*Codegen*: resolver, corrigir) × **apoio** (*Support*: dica, informação, explicação).
- **Instrumento:** só duas perguntas de autoavaliação (escala de 5 pontos) e a frequência de uso de IA (p. 9). Questionário completo e dados no figshare (p. 21).
- **Achados principais:**
  - **Nem todos delegam:** 37,8% não usaram o chatbot. Usar ou não usar não teve efeito mensurável no desempenho (p. 9, 20).
  - **Delegação depois de travar:** ninguém submeteu código gerado na primeira tentativa; a maioria tentou sozinha pelo menos duas vezes e só então pediu a solução. Ainda assim, 73,9% dos que usaram o chatbot pediram a solução completa em algum momento e 65,2% submeteram código quase igual ao gerado (p. 10, 12, 14).
  - **Pouca busca de compreensão:** pedidos de explicação foram só 6,8% dos prompts; ninguém perguntou por que a própria solução não funcionava (p. 10, 20).
  - **Ciclo vicioso:** submeter código errado gerado pela IA e pedir correção de novo, sem perceber que a ferramenta não conseguia ajudar (p. 15).
  - **Uso frequente, delegação mais profunda:** quem relatou usar IA com mais frequência pediu mais código pronto e menos apoio (τ de Kendall = 0,45) e interagiu mais com o chatbot (τ = 0,35) (p. 9, 11).
  - Citam evidência de que a IA aumenta a produtividade e a compreensão **percebidas** sem melhora real, o que pode gerar falsa confiança em iniciantes (Prather et al., 2024; Lee et al., 2025) (p. 15).
- **Limitações:** amostra pequena, de uma disciplina e de um ano; autosseleção (estudantes mais fracos tinham medo de participar); GPT-3.5 em interface de chat, não agentes; a observação pode ter mudado o comportamento (p. 16–17).
- **Uso no TCC:**
  - **Valida as opções do item 2.1:** "começo sozinho e uso IA se travar" é o padrão observado; delegar desde o início foi raro. Reforça o 2.5 (pedir à IA antes de tentar entender).
  - **Hipótese para a análise:** maior frequência de uso (item 1.4) associada a delegação mais profunda (blocos 2 e 3), como o τ = 0,45 observado.
  - **Limitações:** a frequência de uso relatada acompanhou o comportamento observado (τ = 0,35), o que, junto com o ρ = 0,37 do #334, indica que o autorrelato de **frequência** tem validade moderada. A falsa confiança relatada reforça o #538.
  - **Lacuna:** os autores pedem estudos sobre a **percepção** dos estudantes e sobre "quanta autoridade e confiança depositam nessas ferramentas", com questionários (p. 17). O TCC responde a esse pedido, e com agentes.
- **Referências a seguir:** Prather et al. (2024), "The Widening Gap", ICER (já na lista); Mailach et al. (2025) — depender da IA para perguntas conceituais se associa a pior desempenho; Lee et al. (2025) — falsa sensação de confiança; Kazemitabaar et al. (2023) — semelhança de 63% entre código gerado e submetido.

### #192 — Everyday Practitioner Experiences of AI-First Policies Adopted by U.S. Big Tech Companies

Leitura dirigida (complementar). Páginas = páginas do PDF (CHI '26, 18 p.).

- **Referência:** JEONG, K. J.; ZHANG, Z.; DONG, J.; CHUNG, A.; SHIH, P. C. Everyday Practitioner Experiences of AI-First Policies Adopted by U.S. Big Tech Companies. In: CHI '26. Barcelona: ACM, 2026. DOI: 10.1145/3772318.3791271.
- **População e método:** métodos mistos — 18 entrevistas semiestruturadas (40–60 min) com profissionais de grandes empresas de tecnologia dos EUA com política "AI-first" (Meta, Microsoft, Amazon, Google etc.; 7 juniores, 11 seniores) e survey com 42 profissionais (79 respostas, 42 válidas). Análise temática reflexiva e estatística descritiva (p. 3–6). Roteiro e survey completos nos apêndices A.1 e A.2.
- **Construtos e definições:**
  - **Política "AI-first":** arranjo da organização em que o uso de IA é o modo padrão ou preferido de trabalho; inclui ordens formais e normas informais que incentivam ou exigem o uso (p. 1, nota 1).
  - **Validar sugestões da IA:** avaliar e testar o que a IA propõe antes de aceitar, editar ou rejeitar (p. 1, nota 2; p. 3).
  - **Pressão normativa:** não usar IA deixa de ser preferência neutra e passa a ser visto como "ficar para trás" (p. 6).
- **Níveis e categorias:** júnior (< 5 anos de experiência) × sênior (≥ 5 anos), seguindo estudos de engenharia de software (p. 5); prompts por dia em 7 faixas, de "nunca" a "20 ou mais" (Tabela 5, p. 8).
- **Instrumento:** survey de 23 itens, cerca de 10 minutos, com múltipla escolha, escalas de 0 a 10 e perguntas abertas; **itens de checagem de atenção** ("instructed-response"), com exclusão de quem errou (p. 3). Itens: ferramentas usadas, tarefas, frequência e prompts por dia, expectativas e apoio da empresa, práticas com a saída da IA (conferir fonte, testar, editar), preocupações (ex.: "de 1 a 10, quanto a confiabilidade afeta sua confiança na IA generativa?").
- **Achados principais:**
  - **Pressão para usar:** 56% dos entrevistados sentem a política como pressão ("nossa empresa tem a política de usar IA todos os dias"; "se não acompanhar, fica menos competitivo") (p. 6).
  - **Uso intenso:** 83% usam IA diariamente ou com frequência; escrever e depurar código foi o uso mais citado (66,7%); 19,5% enviam mais de 20 prompts por dia (p. 8–9).
  - **Validação concentrada nos seniores:** um sênior gastava 60–70% do tempo revisando a saída da IA e "nunca confia por padrão"; um júnior, cerca de 3%, e disse "normalmente confio na IA". Todos os seniores descreveram um fluxo "confie, mas verifique" (p. 9–10).
  - "Dá para gerar milhares de linhas em cinco minutos, mas entendê-las leva duas horas" (p. 10). Tarefas pequenas ficaram mais rápidas; "grandes mudanças de código ainda exigem o mesmo esforço" (p. 10).
  - **Juniores:** congelamento de contratações de juniores; seniores temem que os juniores virem "usuários passivos" e não desenvolvam a base para avaliar a IA, o que esvaziaria a formação de futuros seniores (p. 10–12).
- **Qualidade:** amostra pequena e por conveniência (bola de neve), só grandes empresas dos EUA; autorrelato; os autores admitem que perguntar sobre validação pode ter induzido o tema (p. 12–13).
- **Uso no TCC:**
  - **Item 7.5:** fonte para a opção "Exige" (políticas AI-first) e para a pressão normativa.
  - **Item 2.8:** o #192 mostra o lado oposto — pressão **para** usar. Candidato a item espelho (usar IA porque é esperado).
  - **Hipótese para a análise:** juniores e estudantes verificam menos (item 2.4e) e confiam mais (bloco 6) que profissionais experientes; coerente com o #539.
  - **Checagem de atenção:** prática a adotar, junto com o alerta de fadiga do #158.
  - **Introdução:** a preocupação com a formação de juniores reforça a relevância da pergunta de pesquisa.
  - **Lacuna:** IA generativa em geral, não agentes; não mede autonomia sem IA; os autores pedem integrar autorrelato com medidas de comportamento (p. 13).
- **Referências a seguir:** Choudhuri et al. — "validating AI suggestions" (ref. 20); Liang et al. (2024) — survey de usuários de assistentes de programação sobre revisão do código (ref. 49).

## Bloco E — Panorama para a lacuna

### #312 — Novice Developers' Perspectives on Adopting LLMs for Software Development: A Systematic Literature Review

Páginas = página do PDF do arXiv (2503.07556v2). A versão publicada no TOSEM (DOI 10.1145/3800580) é de acesso fechado; conferir a paginação se for citar a versão final.

- **Referência:** Ferino, Hoda, Grundy, Treude (Monash University e Singapore Management University). ACM TOSEM, 2025. arXiv 2503.07556. Mesmos autores do #448.
- **População e método:** revisão sistemática segundo Kitchenham; 80 estudos primários de abr./2022 a jun./2025; 7 bases + snowballing; extração com formulário de 40 perguntas e avaliação de qualidade com 8 critérios (p. 5–11). Artefatos: https://github.com/Samuellucas97/SupplementaryInfoPackage-SLR.
- **Construtos e definições:**
  - *Desenvolvedor iniciante:* estudantes de computação ou engenharia de software e desenvolvedores da indústria com **até 2 anos de experiência profissional** (baseado em Tona et al.: "um engenheiro júnior geralmente tem 0–2 anos de experiência") (p. 3–4).
  - Os autores observam que a maioria dos estudos só informa anos de experiência e recomendam caracterizar também a expertise autoavaliada (p. 4).
- **Níveis e categorias:**
  - **Tarefas em que iniciantes usam LLMs** (Tabela 6, p. 13; seção 5, p. 14–17): brainstorming, entendimento do problema, arquitetura e diagramas, busca de informação (68,7% dos estudos), geração de código (56,2%), entendimento de conceitos (40%), entendimento de código (35%), testes, correção de sintaxe, depuração (61,2%), refatoração (12,5%), revisão de código, análise de código.
  - Percepções em quatro grupos: aspectos individuais (emoções, produtividade, confiança, habilidades, motivação), de colaboração na indústria, da própria ferramenta e educacionais (p. 18).
- **Instrumento:** não propõe escala. Mostra que **questionários (37,5%) e entrevistas (23,7%)** são os métodos mais usados nos 80 estudos (p. 11).
- **Achados principais:**
  - Vantagens: produtividade (45 estudos), oportunidades de aprendizagem (25), assistência sempre disponível (15), qualidade do código (9) (p. 18–19).
  - Desafios (p. 21):
    - *Iniciantes não estão prontos para LLMs* (35 estudos): dificuldade de avaliar sugestões que parecem certas.
    - *Perda de oportunidades de aprendizagem* (31 estudos): ao terceirizar tarefas, perdem experiências essenciais; dependência; "potenciais implicações negativas na confiança dos desenvolvedores na própria intuição", confiando mais na IA que em si mesmos.
  - Recomendação dos próprios iniciantes: usar LLMs só depois de não conseguir resolver sozinho (p. 22).
  - Limitação recorrente dos estudos primários: dados autorrelatados e viés de memória (p. 23).
  - A maioria dos estudos é feita com estudantes; **faltam estudos na indústria** (p. 12).
  - Vibe coding não apareceu nos estudos de 2025; recomendam investigar seu impacto nos iniciantes (p. 26).
- **Limitações:** revisão até jun./2025; foco só em iniciantes; ameaças usuais de revisões (estudos perdidos, viés de seleção) (p. 28).
- **Uso no TCC:**
  - **Lacuna**, com três pontos diretos da Tabela 7 (p. 27–28):
    - "estudar quais tarefas os iniciantes se sentiriam confortáveis em terceirizar aos LLMs";
    - consequências da IA nas habilidades de leitura de código;
    - necessidade de estudos na indústria.
  - Ausência de agentes e vibe coding nos estudos até 2025.
  - Definição operacional de júnior (≤ 2 anos de experiência profissional) para os grupos do questionário.
  - Lista de tarefas para completar o bloco 3.
- **Referências a seguir:**
  - Masood, Hoda, Blincoe & Damian (2022), *Like, dislike, or just do it? How developers approach software development tasks*, IST — os autores sugerem replicá-lo para LLMs (p. 20); pode ter itens sobre tarefas.
  - Tona et al. — definição de júnior.
  - Prather et al. (2024), *The Widening Gap* — também citado no #466.
