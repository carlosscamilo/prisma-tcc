# Leitura prioritária (20 artigos)

Segunda filtragem sobre os 154 registros de `resumos.md` (60 Incluir + 94 Talvez). Os números (#) são os mesmos de `resumos.md` e `triagem.md`.

## Critério da segunda filtragem

Cada artigo precisa servir diretamente a pelo menos uma das três funções da revisão (ver `tcc.md`):

1. **Conceito:** ajuda a definir delegação e seus níveis, autonomia/autoeficácia/dependência ou tipos de tarefa.
2. **Instrumento:** traz questionário, escala ou itens que possam ser adaptados.
3. **Lacuna:** mostra o que já se sabe sobre mudança percebida de habilidade e o que falta.

Foram priorizados: estudos com pessoas (não só mineração de repositórios), população de estudantes **e** profissionais, foco em agentes ou em delegação de código (não só chat/explicação), acesso aberto, e não repetir achados entre artigos. Ficaram de fora ensaios sem dados, populações distantes (crianças, ensino médio), estudos sobre ferramentas pedagógicas específicas e relatos de disciplina sem medida de autonomia/dependência.

## Lista

### Bloco A — Delegação e seus níveis (conceito central)

| # | Artigo | Por que ler | Acesso |
|---|---|---|---|
| 230 | From Junior to Senior: Allocating Agency and Navigating Professional Growth in Agentic AI-Mediated SE | O mais próximo da pergunta do TCC: seniores mantêm controle com delegação detalhada; juniores oscilam entre dependência excessiva e evitação. Compara os dois perfis que você vai pesquisar. | aberto · [DOI](https://doi.org/10.1145/3772318.3791642) |
| 492 | Whose Code Is It? How AI Autonomy Reshapes Ownership, Responsibility, and Disclosure | Operacionaliza **três níveis de autonomia da IA** (alta/média/baixa). Base direta para os itens de "profundidade de delegação". | aberto · [DOI](https://doi.org/10.1145/3742413.3789121) |
| 448 | Towards an Appropriate Level of Reliance on AI: A Preliminary Reliance-Control Framework | Framework dependência × controle (dependência excessiva vs. insuficiente). Bom para definir o construto. | aberto · [DOI](https://doi.org/10.1145/3803437.3806704) |
| 249 | Grasping AI Reliance … through the AIRELI Persona Taxonomy | Três personas (autossuficiente, condicionado à compreensão, guiado pela IA) e "dívida de compreensão". Pode virar tipologia para classificar respondentes. | aberto · [DOI](https://doi.org/10.1145/3794763.3794804) |
| 118 | Code with Me or for Me? How Increasing AI Automation Transforms Developer Workflows | Primeiro estudo controlado copilot vs. agente. Diferencia "assistente" de "agente" — distinção que o questionário precisa fazer. | aberto · [DOI](https://doi.org/10.1145/3772318.3790850) |
| 336 | Programming by Chat: A Large-Scale Behavioral Analysis of 11,579 Real-World AI-Assisted IDE Sessions | Mostra **o que** se delega na prática (diagnóstico, compreensão, validação) e como se negocia a autonomia do agente. Fonte de categorias de delegação. | aberto · [DOI](https://doi.org/10.1145/3832783.3834377) |

### Bloco B — Tipos de tarefa

| # | Artigo | Por que ler | Acesso |
|---|---|---|---|
| 317 | On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub | Tarefas mais delegadas ao Claude Code (refatoração, documentação, testes). Ajuda a montar a lista de tipos de tarefa. | aberto · [DOI](https://doi.org/10.1145/3798166) |
| 93 | Beyond the Hype: The Efficiency-Throughput Gap with GitHub Copilot | Survey com profissionais: em quais tarefas a IA ajuda mais/menos **e** percepção de melhora de habilidade. | aberto · [DOI](https://doi.org/10.1145/3797488) |
| 334 | Product Manager Practices for Delegating Work to Generative AI | Framework de **delegação seletiva** (como se decide o que delegar), survey n=885. População são PMs, então use pelo framework e pelo desenho do survey, não pelos achados. | aberto · [DOI](https://doi.org/10.1145/3786583.3786849) |

### Bloco C — Autonomia, autoconfiança, dependência e instrumentos

| # | Artigo | Por que ler | Acesso |
|---|---|---|---|
| 466 | Usage, Effects and Requirements for AI Coding Assistants in the Enterprise | Revisa **35 surveys** de usuários de assistentes (profissionais e estudantes). Atalho para achar instrumentos existentes. | aberto · [DOI](https://doi.org/10.1145/3786181.3788727) |
| 536 | Evolution of Programmers' Trust in Generative AI Programming Assistants | Mede confiança com **instrumentos de survey já existentes**; estudantes concluem que a ferramenta "exige programador competente". | aberto · [DOI](https://doi.org/10.1145/3769994.3770029) |
| 539 | Eyes on the Code: Mapping Critical Thinking … Student-LLM Coding Interactions | Autoconfiança, dependência e confiança no LLM medidas por questionário e relacionadas entre si — o tipo de associação que o TCC quer medir. | aberto · [DOI](https://doi.org/10.1145/3750069.3750397) · [PDF](https://dl.acm.org/doi/pdf/10.1145/3750069.3750397) |
| 265 | Integrating AI-Assisted Programming Tools into Project-Based Web Development Education: A Dynamic Decay Strategy | Mede **autoeficácia em programação** (escala) e acha relação em U invertido entre frequência de uso e aprendizagem. | aberto · [DOI](https://doi.org/10.1145/3828183.3828429) |
| 158 | Deliverables Are Not Understanding in the AI Era | Questionário de 44 itens com itens muito próximos do seu construto ("sei quando parar de usar prompts e programar manualmente", "consigo explicar por que a solução funciona"). | aberto · [DOI](https://doi.org/10.1145/3803437.3805794) |

### Bloco D — Mudança percebida e autonomia sem IA

| # | Artigo | Por que ler | Acesso |
|---|---|---|---|
| 38 | Agents That Teach: Towards Designing Incidental Learning Back into AI-Assisted SD | Conceitos de atrofia de habilidades e **dívida de conhecimento** ao delegar a agentes. Bom para a justificativa. | aberto · [DOI](https://doi.org/10.1145/3832783.3834557) · [PDF](https://dl.acm.org/doi/pdf/10.1145/3832783.3834557?download=true) |
| 196 | Evolving with AI: A Longitudinal Analysis of Developer Logs | Telemetria de 2 anos vs. survey: profissionais **percebem** mudanças mínimas que os logs mostram. Essencial para discutir o limite do autorrelato no seu método. | aberto · [DOI](https://doi.org/10.1145/3744916.3787811) |
| 538 | Exploring the Design Space of Cognitive Engagement Techniques with AI-Generated Code (Kazemitabaar et al.) | Mede desempenho **sem IA** em tarefas isomórficas e o desalinhamento entre habilidade percebida e real. Provavelmente é o Kaz24 citado em `tcc.md` (IUI 2025, preprint de 2024) — confirmar. | aberto · [DOI](https://doi.org/10.1145/3708359.3712104) · [PDF](https://arxiv.org/pdf/2410.08922) |
| 550 | How Do Programming Students Use Generative AI? | A maioria dos estudantes pede a solução completa; quem usa IA com frequência pede mais. Evidência de profundidade de delegação entre estudantes. | aberto · [DOI](https://doi.org/10.1145/3715762) · [PDF](https://dl.acm.org/doi/pdf/10.1145/3715762) |
| 192 | Everyday Practitioner Experiences of AI-First Policies Adopted by U.S. Big Tech Companies | Profissionais: 56% temem ficar menos competitivos **sem IA**; pressão organizacional para delegar. Entrevistas + survey. | aberto · [DOI](https://doi.org/10.1145/3772318.3791271) |

### Bloco E — Panorama para a lacuna

| # | Artigo | Por que ler | Acesso |
|---|---|---|---|
| 312 | Novice Developers' Perspectives on Adopting LLMs for Software Development: A Systematic Literature Review | RSL com 80 estudos sobre estudantes e devs com até 2 anos de experiência, incluindo as tarefas em que usam LLMs. Mostra o que já foi feito. **Acesso fechado** — tentar pelo Periódicos CAPES/biblioteca; se não conseguir, trocar pelo #474 (reserva). | fechado · [DOI](https://doi.org/10.1145/3800580) |

## Reservas (ler se sobrar tempo ou se algum da lista decepcionar)

| # | Artigo | Motivo | Acesso |
|---|---|---|---|
| 54 | An Empirical Analysis of LLM Usage in Software Engineering Course Projects | Percepção vs. atividade real de 158 estudantes (complementa o #196 para estudantes). | aberto · [PDF](https://dl.acm.org/doi/pdf/10.1145/3859283?download=true) |
| 210 | Fast and Fleeting: Evaluating ChatGPT's Impact on Students' Computational Thinking | Ganho rápido que não se mantém; questionário de confiança e dificuldade percebida. | aberto · [DOI](https://doi.org/10.1145/3794860.3794894) |
| 614 | Generative AI in Introductory Programming Instruction: The Assistance Dilemma | Quem lê/escreve código pior depende mais da IA. | fechado · [DOI](https://doi.org/10.1145/3649165.3690111) |
| 103 | Building Software by Rolling the Dice: A Qualitative Study of Vibe Coding | Espectro entre confiar totalmente e inspecionar o código. | aberto · [DOI](https://doi.org/10.1145/3797105) |
| 474 | Vibe Coding in Practice: … a Grey Literature Review | Substituto do #312 se ele não estiver acessível. | aberto · [DOI](https://doi.org/10.1145/3786583.3786866) |
| 134 | Configurable AI Coding Assistants: Designing For Developers Who Like to Be in Control | Controle desejado por profissionais; survey com 33 opções de configuração. | aberto · [DOI](https://doi.org/10.1145/3803437.3806709) |
| 23 | Adoption of GenAI in the German Software Engineering Industry | Survey n=109 sobre profundidade de uso; experiência modera benefícios. | sem informação |
| 360 | RelianceScope: An Analytical Framework for Examining Students' Reliance on GenAI Chatbots | Nove padrões de dependência (pedido de ajuda × uso da resposta). | aberto · [PDF](https://dl.acm.org/doi/pdf/10.1145/3774398.3811612?download=true) |

## Ordem de leitura sugerida

1. #230, #492, #448, #249 — fecham o vocabulário (delegação, autonomia, dependência).
2. #466, #536, #158, #265 — garimpar itens e escalas para o questionário.
3. #336, #317, #93 — montar a lista de tipos de tarefa.
4. Restante.
