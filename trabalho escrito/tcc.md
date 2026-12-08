# TCC

## Definições até agora

- **Fenômeno:** uso de agentes que recebem a delegação da escrita e da escolha do código.
- **Participantes possíveis:** estudantes e profissionais; há acesso a ambos.
- **Método viável:** questionário aplicado uma vez. Sem teste prático ou acompanhamento longitudinal.
- **Recortes de interesse:** profundidade e tipo de delegação; tipos de tarefa; autonomia percebida para programar sem agente; mudança percebida desde que começou a usar agentes.
- **Limite da conclusão:** o questionário medirá relatos e associações, não comprovará perda de habilidade nem causalidade.

### Pergunta provisória

Como o tipo e a profundidade da delegação a agentes, em diferentes tarefas de programação, se relacionam com a autonomia percebida para trabalhar sem IA, e como estudantes e profissionais percebem mudanças nessa autonomia?

### Papel da revisão de literatura

A revisão serve ao questionário:

1. Definir os conceitos a medir (delegação e seus níveis, autonomia/autoeficácia, tipos de tarefa).
2. Encontrar instrumentos e escalas existentes para adaptar.
3. Mostrar a lacuna que o estudo cobre.

## Buscas na literatura

| Busca | Base | Data da busca | Campos pesquisados | Filtros | String de busca | Foco | Leitura inicial |
|---|---|---|---|---|---|---|---|
| 627 resultados | ACM Digital Library | 26/10/2026 | Anywhere | Nenhum | `("coding agent" OR "AI coding agent" OR "AI coding assistant" OR "agentic coding" OR "vibe coding") AND (programming OR "software development") AND (delegation OR autonomy OR reliance OR dependence OR "self-efficacy" OR "code comprehension")` | Agentes de programação, delegação, autonomia, dependência e compreensão de código | Mais próxima do uso profissional e das formas de delegar ou supervisionar o agente. |
| 318 resultados | ACM Digital Library | 26/10/2026 | Anywhere | Nenhum | `("AI-generated code" OR "LLM-generated code") AND (programming OR "programming education") AND ("cognitive engagement" OR "code comprehension" OR "learning transfer")` | Código gerado por IA, engajamento cognitivo, compreensão e transferência da aprendizagem | Mais próxima da literatura educacional e de estudantes, incluindo estudos como Kaz24. |

## Critérios de triagem

Aplicados na triagem por título e resumo. Detalhes e números em `triagem.md`.

### Inclusão (atender pelo menos um)

- **IC1:** descreve ou classifica formas, níveis ou profundidade de delegação a assistentes ou agentes de IA em programação.
- **IC2:** mede ou discute autonomia, autoeficácia, dependência ou confiança de quem programa e/ou estuda programação com IA.
- **IC3:** analisa o uso de IA em diferentes tipos de tarefa de programação.
- **IC4:** investiga estudantes ou profissionais e as mudanças percebidas nas próprias habilidades e/ou conhecimentos de programação e computação.
- **IC5:** propõe ou usa um questionário ou escala aplicável ao instrumento deste estudo.

### Exclusão

- **EC1:** registro não é um estudo (volume de anais, editorial, prefácio, proposta de workshop, relato de evento).
- **EC2:** foco apenas no desempenho técnico do modelo (benchmarks, geração de código, segurança, correção), sem envolver pessoas.
- **EC3:** apresenta ferramenta ou sistema sem avaliar o uso por pessoas.
- **EC4:** não trata de programação.
- **Sem IC:** não se encaixa em nenhuma exclusão acima, mas também não atende a nenhum critério de inclusão (ex.: mineração de repositórios sem percepção de pessoas, ensaios gerais).

### Resultado da triagem por título e resumo

| Decisão | Registros |
|---|---|
| Incluir | 60 |
| Talvez | 94 |
| Excluir | 491 |
| **Total** | **645** |

Pré-classificação a ser revisada pelo autor. Detalhes, justificativas e listas em `triagem.md`. Os 154 registros Incluir + Talvez, com resumos traduzidos, estão em `resumos.md`.

## Segunda filtragem: 20 artigos para leitura

Dos 154 registros (60 Incluir + 94 Talvez), foram selecionados 20. Lista completa, justificativas e links em `leitura_prioritaria.md`.

**Critério:** cada artigo precisa servir diretamente a pelo menos uma das três funções da revisão — conceito, instrumento ou lacuna. Foram priorizados estudos com pessoas (não só mineração de repositórios), com estudantes e profissionais, sobre agentes ou delegação de código, com acesso aberto e sem achados repetidos. Ficaram de fora ensaios sem dados, populações distantes (crianças, ensino médio), estudos de uma ferramenta pedagógica específica e relatos de disciplina sem medida de autonomia ou dependência.

Os 20 foram organizados em cinco blocos:

| Bloco | Tema | Artigos |
|---|---|---|
| A | Delegação e seus níveis | #230, #492, #448, #249, #118, #336 |
| B | Tipos de tarefa | #317, #93, #334 |
| C | Autonomia, autoconfiança, dependência e instrumentos | #466, #536, #539, #265, #158 |
| D | Mudança percebida e autonomia sem IA | #38, #196, #538, #550, #192 |
| E | Panorama para a lacuna | #312 |

Reservas (8): #54, #210, #614, #103, #474, #134, #23, #360.

### Base (8) e complementares (12)

Os 20 foram divididos em dois níveis de leitura.

**Base — leitura completa e extração na matriz.** São os que sustentam as decisões do questionário.

| # | Artigo | Papel no TCC |
|---|---|---|
| 230 | From Junior to Senior (CHI '26) | Pergunta central: juniores e seniores, delegação e dependência |
| 492 | Whose Code Is It? (IUI '26) | Níveis de autonomia da IA; base da escala de delegação |
| 448 | Reliance-Control Framework | Definição de dependência e controle |
| 249 | AIRELI Persona Taxonomy (ICPC '26) | Tipologia de dependência |
| 466 | Usage, Effects and Requirements… (LLM4Code '26) | Revisão de 35 surveys; mapa de instrumentos |
| 536 | Evolution of Programmers' Trust (Koli Calling '25) | Escala de confiança já usada com estudantes |
| 196 | Evolving with AI (ICSE '26) | Limite do autorrelato |
| 312 | Novice Developers' Perspectives (RSL) | Panorama dos estudos sobre iniciantes; lacuna |

**Complementares — leitura dirigida** (resumo, método e resultados), para citar achados pontuais: #118, #336, #317, #93, #334, #539, #265, #158, #38, #538, #550, #192.

### Acesso ao texto completo

- 13 dos 20 têm versão aberta no arXiv: #230, #448, #118, #336, #317, #334, #466, #536, #38, #196, #538, #550, #312.
- #492 e #249 foram baixados da ACM e estão em `artigos baixados/`. Com isso, os 8 da base estão acessíveis.
- PDFs baixados pela biblioteca em 23/11/2026: #93, #539, #265, #158, #192.

## Extração e construção do questionário

### O que foi feito

1. **Matriz de extração** criada em `matriz_extracao.md`, com uma ficha por artigo: referência; população e método; construtos e definições; níveis e categorias; instrumento; achados; uso no TCC; referências a seguir. Cada informação traz a página do PDF para conferência. No topo, uma tabela-resumo por construto.
2. **Esqueleto do questionário (versão 0)** criado em `questionario_v0.md`, montado a partir dos recortes do TCC, antes de terminar a leitura. A leitura passa a servir para preencher e justificar cada bloco:
   - 0: elegibilidade e consentimento;
   - 1: perfil de uso (só o necessário para direcionar o resto);
   - 2: profundidade de delegação;
   - 3: tipo de tarefa;
   - 4: autonomia percebida sem IA;
   - 5: mudança percebida;
   - 6: confiança e dependência;
   - 7: perfil complementar (movido para o fim, ver decisões).
3. **Leitura completa de três artigos da base** (#466, #536, #492), com fichas preenchidas e itens levados para o questionário:
   - **#492:** item sobre o jeito típico de trabalhar, de "sozinho, sem IA" a "dependo principalmente da IA" (vira o item 2.1); níveis de autonomia baixo/médio/alto (base do item 2.2); itens de atribuição de responsabilidade (opcionais no bloco 6).
   - **#536:** escala de confiança de 6 itens de Amoozadeh et al. (2024), Likert 1–5 (bloco 6); modelo de pergunta sobre mudança percebida.
   - **#466:** fração do código gerado que a pessoa mantém (item 2.3); lista de tipos de tarefa (bloco 3); perguntas abertas sobre como o trabalho mudou e o que aconteceria sem IA (blocos 4 e 5). A revisão de 35 surveys aponta a ausência de estudos sobre fluxos agênticos — argumento para a lacuna.

### Versão atual do questionário (v3, 02/12/2026)

Arquivo: `questionario_v3.md`. **40 perguntas e 48 respostas**, contando o filtro e cada subitem, mais 1 checagem de atenção; 1 pergunta aberta; cerca de 10 minutos.

| Bloco | Itens na v3 |
|---|---|
| 0. Elegibilidade | 0.1 TCLE; 0.2 filtro (já usou IA para programar) |
| 1. Perfil de uso | 1.1 grupo; 1.2 ferramentas; 1.3 ferramenta mais usada; 1.4 frequência de uso |
| 2. Profundidade da delegação | 2.1 jeito de trabalhar; 2.2 modo de uso (5 níveis, dois de agente); 2.3 pede à IA antes de tentar entender; 2.4 delegação no desconhecido; 2.5 controle do agente (só para quem usa agentes, 4 subitens); 2.6 motivos para não usar (3 subitens); 2.7 pressão para usar |
| 3. Tipo de tarefa | 3.1–3.10, escala de "não faço" a "a IA faz, eu não reviso" |
| 4. Autonomia sem IA | 4.1 confiança sem IA; 4.2 conseguiria sem IA (4 etapas); 4.3 frustração se a IA cai; 4.4 explicar o que a IA mudou; 4.5 autoeficácia (múltipla escolha) |
| 5. Mudança percebida | 5.1 dependência; 5.2 capacidade sem IA; 5.3 aprendizagem com os problemas (5.1–5.3 em ordem aleatória); 5.4 aberta, exemplo concreto |
| 6. Confiança | 6.1 acredita mesmo sem certeza; 6.A checagem de atenção; 6.2 confiança geral; 6.3 confiança em avaliar o código |
| 7. Perfil complementar | 7.1 anos programando; 7.2 anos de trabalho; 7.3 nível; 7.4 tempo de uso de IA; 7.5 política da organização; 7.6 anos na graduação (só graduação) |

**Histórico das versões:** v0 (`questionario_v0.md`, arquivo de trabalho com as fontes de cada item); v1 (23/11, primeira versão limpa); v2 (28/11, + item 7.6); v3 (02/12, 12 itens cortados). **Atenção:** as decisões abaixo foram registradas com a numeração da v0. Correspondência v0 → v3: 2.5→2.3, 2.6→2.4, 2.7→2.5, 2.8→2.6, 2.9→2.7; 4.6→4.5; 5.4→5.3, 5.5→5.4; 6.4→6.1, 6.6→6.2, 6.9→6.3. Cortados na v3: 2.3, 2.4, 4.5, 4.x, 5.3, 6.1, 6.2, 6.3, 6.5, 6.7, 6.8 e 6.10 (numeração da v0).

### Decisões e observações até aqui

- **Níveis de delegação (item 2.2):** os níveis do #492 param em "conversa". Foram acrescentados dois níveis de agente, justificados pelo #118 (definição de agente), pelo #336 (perfil "delegação por continuação") e pelo #448 (entregar ou perder o controle): **agente supervisionado** (eu acompanho e aprovo cada passo) e **agente com autonomia** (passo a tarefa e as restrições e reviso só no fim). Falta citar Parasuraman et al. (2000).
- **Delegação × uso (#334):** delegar é a decisão, anterior ao uso, de transferir execução e responsabilidade à IA. A frequência de uso (item 1.4) fica separada das perguntas de delegação (blocos 2 e 3).
- **Bloco 3:** reduzido de 14 para 10 tarefas pela taxonomia do #336, com a tarefa nova "configurar ambiente e executar comandos". Conferido com o #317: todas as categorias de PRs de agente estão cobertas. A tarefa 3.7 virou "escrever testes e verificar se o código funciona" e a 3.5 passou a incluir estilo e padrões do projeto.
- **Itens novos:** 2.7 (como a pessoa controla o agente: restrições, arquivos de regras, pedido de plano, "você decide"; #336 e #317); 2.8 (motivos para não delegar: identidade, responsabilização, normas do time; #334); 4.4 (consigo explicar o que a IA mudou; #118); 4.5 (com IA faço o que não faria sozinho; #118).
- **Ordem dos blocos:** o perfil foi dividido. O bloco 1 ficou só com o necessário para direcionar o questionário (grupo, ferramentas, ferramenta mais usada, frequência) e o restante foi para o bloco 7, no fim, como recomendou o piloto do #334. Os itens foram renumerados (ex.: política da organização é agora o 7.5; o corte de 2 anos é o 7.2).
- **Item 7.6 (28/11/2026):** anos na graduação, contando o atual (1 a 6+), só para estudantes de graduação. Adaptado do pré-questionário do #492 (Q4, p. 17 do PDF). Serve à análise por nível entre estudantes, junto com o 7.3 (autoavaliação) e o 7.1 (anos programando); apoio do #539, do #158 e de Prather et al. (2024).
- **Hipótese de moderação (Prather et al., 2024):** a relação entre delegação e autonomia percebida pode depender do nível: delegar acelera quem já domina e mascara as lacunas de quem tem dificuldade ("ilusão de competência"). Analisar também por nível autoavaliado (7.3) e por experiência (7.1–7.2), não só estudantes × profissionais. Prather também reforça a limitação do autorrelato de uso (estudante negou ter usado o Copilot que usou, p. 21 do arXiv).
- **Ajustes pelos questionários publicados (23/11/2026):** escala de confiança dos itens 4.1, 6.7 e 6.8 (6.9 e 6.10 na v0) com os cinco pontos rotulados (nada / um pouco / moderadamente / muito / extremamente confiante), como em Lee et al. (2025) e no #249; item 7.5 com "Não há política ou é neutra" e "Não sei" (#448); itens fechados do bloco 5 em ordem aleatória (#196). A ferramenta de coleta precisa de ramificação e de ordem aleatória.
- **Tamanho:** **40 perguntas e 48 respostas** (v3, 02/12/2026), contando o filtro, mais 1 checagem de atenção; cerca de 10 minutos. **Decisão revista:** a ideia de não cortar antes do piloto foi abandonada, porque questionários longos levam a respostas desatentas. Saíram 12 itens (v2 → v3): 2.3 (código mantido), 2.4 (quem faz cada etapa, repetia o bloco 3), 4.5 (com IA faço o que não faria), 4.7 (aberta sobre parar de usar IA), 5.3 (mudança por habilidade), 6.1, 6.2, 6.3 e 6.5 (escala de confiança reduzida a 2 itens), 6.8 (confiança na IA) e os opcionais 6.9 e 6.10. O 2.6 (delegação no desconhecido) foi mantido por decisão própria. Próximos candidatos, se o piloto pedir: 2.6–2.7 da v3 (motivos e pressão), 3.9–3.10 e 4.3.
- No #492, a percepção de controle não muda quando a IA escreve todo o código. Relatos de autonomia e controle podem não acompanhar a delegação real; isso entra na discussão das limitações.
- As traduções dos itens são provisórias e precisam passar pelo piloto.

### Pendências do questionário

- ~~**Bloco 4 (autonomia sem IA):** decidir se entra uma escala validada de autoeficácia em programação.~~ Resolvido: item de múltipla escolha adaptado da versão curta do CPSES (4.5 na v3). Pendente só conferir os itens no original de Ramalingam & Wiedenbeck (1998).
- ~~**Item 2.4 (verificação do código gerado):** depende do #448 e do #249.~~ Resolvido com as etapas do #249; depois cortado na v3, porque repetia o bloco 3.
- ~~**Tamanho:** o questionário está crescendo; cortar itens antes do piloto.~~ Primeiro decidido não cortar; revisto em 02/12/2026: cortados 12 itens (v3, 40 perguntas).
- **Bloco 5 (mudança percebida):** reorganizado no formato do #196 ("diminuiu muito → aumentou muito"), com item de mudança na dependência. Questionário completo do #196 conferido no Zenodo (23/11/2026). Falta conferir os itens de Butler et al. (2024).
- ~~**Item 2.2 (níveis de delegação):** validar os níveis de agente.~~ Resolvido com a leitura dirigida do #118 e do #336 (ver abaixo).

### Leitura dirigida dos complementares

- **#118 (copilot × agente, 20 estudantes):** dá a definição de agente que sustenta os níveis 4–5 do item 2.2 (p. 3–4). Com o agente, os participantes fizeram tarefas que não conseguiriam antes (item novo 4.5), mas 55% entenderam melhor o que o Copilot fez (item novo 4.4).
- **#336 (75 mil mensagens do Cursor e do Copilot):** a taxonomia de 7 intenções serviu para reduzir o bloco 3 de 14 para 10 tarefas, com a tarefa nova "configurar ambiente e executar comandos". O perfil "delegação por continuação" (9,5%) sustenta o nível 5 do item 2.2. As formas de controle observadas (restrições, arquivos de plano) viraram o item novo 2.7.
- **#317 (567 PRs do Claude Code × 567 humanos):** o agente é usado bem mais para testes (18,8% × 4,5%), refatoração e documentação; 45,1% dos PRs de agente aceitos ainda passam por correção humana. Confirmou a lista do bloco 3 e o subitem 2.7(b) (recomenda arquivo de regras como o CLAUDE.md). Hipótese para a análise: mais delegação em testes, documentação e refatoração do que em entender e planejar.
- **#334 (885 gerentes de produto na Microsoft):** definição de delegação × uso para o referencial; modelo de delegação seletiva (identidade, responsabilização, dinâmicas sociais), que virou o item 2.8; uso relatado × telemetria com correlação moderada (ρ = 0,37), que entra nas limitações; e a recomendação de pôr o perfil no fim.
- **#550 (37 estudantes com chatbot opcional, comportamento registrado):** a delegação vem depois de travar (confirma a opção "começo sozinho e uso IA se travar" do 2.1), mas 73,9% acabaram pedindo a solução completa; pedidos de explicação foram só 6,8% (reforça o 2.5). Hipótese para a análise: maior frequência de uso (1.4) associada a delegação mais profunda (τ = 0,45 no estudo). A frequência relatada acompanhou o comportamento observado (τ = 0,35), o que, com o ρ = 0,37 do #334, indica validade moderada para perguntas sobre frequência. Os autores pedem estudos sobre percepção e confiança dos estudantes (p. 17), o que reforça a lacuna.
- **#93 (Copilot na Okta, 95 engenheiros, survey + métricas):** uso relatado × medido com ρ = 0,44 (terceira evidência de validade moderada); habilidade percebida e motivação subiram muito, mas PRs e linhas de código não mudaram ("efficiency-throughput gap"), o que levou a explicitar "sem ajuda de IA" no item 5.3. Copilot mais útil para código repetitivo, configuração e testes do que para lógica complexa. Hipótese para a análise: mais delegação em código repetitivo, configuração e testes do que em lógica complexa e planejamento (bloco 3). Estudou só autocompletar e chat; os autores dizem que recursos mais avançados merecem investigação separada (p. 77).
- **#539 (26 estudantes, ChatGPT + rastreamento ocular):** mais confiança nas respostas da IA associada a menos pensamento crítico; mais autoconfiança associada a mais pensamento crítico e menos uso (resumo, p. 1–2). Novatos usaram a IA para concluir a tarefa e não perceberam as alucinações; só os experientes perceberam (p. 7). Hipótese para a análise: mais confiança na ferramenta (bloco 6) associada a delegação mais profunda e menos verificação (2.4e); mais confiança em programar sem IA (bloco 4) associada a menos delegação. Artigo frágil (resultado do resumo não aparece nos resultados; números inconsistentes): citar só como apoio.
- **#265 (35 estudantes, agente TRAE, um semestre):** usou uma versão curta do CPSES (Ramalingam & Wiedenbeck, 1998; 7 itens, α = 0,87), que fechou o item 4.6 (autoeficácia sem IA, em múltipla escolha por decisão própria: mais rápida, mas sem graduação e sem α). Relação em U invertido entre frequência de uso e resultados: o grupo de uso alto teve menos originalidade e só 50% de aprovação na entrevista simulada; a consciência da própria dependência foi menor no uso alto (37,5%) que no médio (76,5%). Na análise, comparar faixas de frequência do item 1.4, além da correlação de Spearman. Os três modos de uso (gerar código, explicação, autonomia do agente) apoiam o 2.2. Cautela: um autor, grupo de comparação histórico, subgrupos pequenos.
- **#158 (duas disciplinas full-stack, 409 respostas, questionário no figshare):** sistemas funcionando que os estudantes não conseguiam explicar; notas altas nos trabalhos e baixas na prova sem consulta. Itens quase iguais ao 4.4 (Q44, 75,7% concordam) e ao 6.4 (Q35, 33,3%); as etapas Q10–Q14 confirmam o bloco 3. Com 47 perguntas, os autores suspeitaram de fadiga: o piloto vai observar abandono e respostas em linha reta.
- **#192 (18 entrevistas + survey com 42 profissionais de big techs "AI-first"):** pressão normativa para usar IA (56%) virou o item 2.9, espelho do 2.8; fonte da opção "Exige" do 7.5. Validação concentrada nos seniores (60–70% do tempo × 3% de um júnior que "normalmente confia na IA"). Hipótese para a análise: estudantes e juniores verificam menos (2.4e) e confiam mais (bloco 6) que profissionais experientes. Usou checagem de atenção, adotada no bloco 6 (6.A). Trata de IA generativa em geral, não de agentes, e não mede autonomia sem IA.
- **Reforço da lacuna:** nenhum dos quatro mede autonomia percebida sem IA nem estuda agentes de terminal com usuários experientes. O #118 teve só iniciantes em agentes, o #336 excluiu agentes de linha de comando, o #317 analisa PRs sem ouvir as pessoas e o #334 estuda gerentes de produto.

### Síntese da base: lacuna e limitação

Com os 8 artigos da base extraídos (fichas em `matriz_extracao.md`), a lacuna do estudo pode ser sustentada assim:

- **Faltam estudos sobre agentes.** A revisão de 35 surveys do #466 aponta a "ausência notável de análise de fluxos agênticos" (p. 3). Os níveis de autonomia do #492 param em "conversa" (p. 3–4), o #249 usou só ChatGPT (p. 10) e a revisão do #312 não encontrou estudos de vibe coding com iniciantes até jun./2025 (p. 26). O #93 estudou só autocompletar e chat e diz que recursos mais avançados "merecem investigação separada" (p. 77).
- **Faltam comparações entre grupos e estudos fora da universidade.** A maioria dos estudos usa só estudantes (#312, p. 12; #492, #249, #536); o #466 diz que nenhum estudo compara grupos (p. 3). O #230 compara juniores e sêniores, mas é qualitativo, com 20 pessoas (p. 4, 16). No #539, só os estudantes experientes perceberam os erros da IA e passaram de adotar a resposta a supervisioná-la (p. 3, 7), o que justifica analisar por experiência (itens 7.1–7.3) e comparar grupos. Os estudos com estudantes em disciplinas (#265, #158, #550, #539) também não comparam com profissionais, e o #192, com profissionais, trata de IA generativa em geral, não de agentes.
- **Pedido explícito por estudos sobre o que se delega.** O #312 lista como lacuna "estudar quais tarefas os iniciantes se sentiriam confortáveis em terceirizar aos LLMs" (Tabela 7, p. 27–28) e os efeitos na leitura de código e na confiança na própria intuição (p. 21).
- **Indícios de que delegação e autonomia percebida se relacionam, mas em amostras pequenas:** a confiança dos juniores em programar sem IA caiu depois de uma tarefa com agente (#230, p. 8); os participantes guiados pela IA não terminaram a tarefa sem IA (#249, p. 6–7); a percepção de controle não acompanha o aumento de autonomia da IA (#492, p. 12).

**Limitação central do método:** o #196 mostra que profissionais percebem pouca mudança onde dois anos de telemetria mostram mudança clara (p. 9–11). O questionário mede percepção e relato, como já previsto em "Limite da conclusão". O #334 (p. 4) mostra que a frequência de uso relatada tem correlação só moderada com a telemetria (ρ = 0,37); o #550 (τ = 0,35) e o #93 (ρ = 0,44) encontraram o mesmo padrão. No #93 (p. 73), a habilidade percebida subiu muito sem mudança na produção. No #265 (p. 7), quem mais usava IA tinha menos consciência da própria dependência (37,5% × 76,5% no uso médio). No #158 (p. 4, 7, 10), 73% se diziam confiantes no conteúdo, mas o desempenho na prova sem consulta foi bem mais fraco que nos trabalhos. O #249 (p. 5) acrescenta que relatar uso não é o mesmo que depender. O #538 (p. 14) mostra que, entre estudantes que só recebiam o código pronto, a capacidade percebida não se correlacionou com o desempenho real sem IA (ρ = 0,16, n.s.); quem mais delega sem se engajar pode superestimar a própria autonomia, o que afeta a leitura do bloco 4. Macnamara et al. (2024), citado no #38, indicam perda de habilidade sem que a pessoa perceba. Mitigações: perguntar sobre comportamentos e frequências concretas, pedir exemplos e não tratar o bloco 5 como medida de mudança real.

## O que falta (atualizado em 07/12/2026)

Pendências marcadas com `\pendente` no texto em `latex-template/`.

| # | Pendência | Onde | Quem faz | Depende de | Status |
|---|---|---|---|---|---|
| 1 | Análise temática da 5.4: codificar as respostas, confirmar os temas e contar as respostas por tema | `analise/saida/respostas_abertas_5_4.csv` e `resultados.tex` | Autor | — | ✅ Feito (07/12/2026): decisões em `revisao_codificacao_5_4.md`; 6 temas, P26 não classificada; seção reescrita. Para a discussão (pendência 4): P11 e P17 falam de autonomia *com* IA |
| 2 | Descrever a codificação na metodologia e incluir Braun e Clarke (2006) no `.bib` | `metodologia.tex` | Claude | 1 | ✅ Feito (07/12/2026): agrupamento por temas com apoio de IA e revisão humana; sem Braun e Clarke, por decisão do autor |
| 3 | Definir autonomia percebida e autoeficácia, com base nos artigos (Ramalingam e Wiedenbeck, Bandura via eles) | `referencial-teorico.tex` | Claude | — | ✅ Feito (07/12/2026): Bandura via Ramalingam e Wiedenbeck (1998, p. 367–369, 376); autonomia percebida como autoeficácia na condição "sem IA" |
| 4 | Conclusão com a discussão, respondendo à pergunta de pesquisa; remove também o aviso no fim dos resultados | `conclusao.tex` e `resultados.tex` | Claude (rascunho) e autor (revisão) | 1 | Rascunho feito (07/12/2026); falta a revisão do autor |
| 5 | Resumo em português, com os resultados e a contribuição | `resumo.tex` | Claude (rascunho) e autor (revisão) | 4 | Rascunho feito (07/12/2026); falta a revisão do autor |
| 6 | Abstract em inglês | `resumo.tex` | Claude (rascunho) e autor (revisão) | 5 | Rascunho feito (07/12/2026); falta a revisão do autor |
| 7 | Conferir a definição de *vibe coding* nas fontes primárias | `referencial-teorico.tex` | Claude | PDFs do #103 (Chou et al.) e do #474 (Fawzy et al.) | ✅ Feito (07/12/2026): definição de Fawzy et al., espectro e acepção estrita de Chou et al.; vibe coding usado no sentido estrito, distinto do agente com autonomia |
| 8 | Validar os dois níveis de agente | `referencial-teorico.tex` | Autor e orientador | Conversa com o orientador | ✅ Resolvido (07/12/2026): critério cumulativo ancorado em Parasuraman et al. (2000, Tabela I, p. 287: conversa = 4, supervisionado = 5, autonomia = 7); coerência do 2.2 nos resultados; limitação registrada. Falta só o orientador concordar |
| 9 | Escopo da busca: ACM Full-Text Collection ou Guide to Computing Literature | `metodologia.tex` | Autor | — | ✅ Feito (07/12/2026): ACM Full-Text Collection; registrado também nas limitações |
| 10 | Cronograma (não aparece no PDF; a seção está comentada no `main.tex`) | `cronograma.tex` | Autor | Decidir se entra no TCC final | Opcional |

**Ordem sugerida:** 3 → 1 → 2 → 4 → 5 → 6 → 7 → 8 → 9.

## Próximos passos

1. ~~Ler e extrair os 8 artigos da base.~~ Concluído.
2. Fontes originais (busca feita em 23/11/2026; metadados conferidos no Crossref; chaves já no `referencias.bib`):
   - ✅ **Amoozadeh et al. (2024)**, SIGCSE, DOI 10.1145/3626252.3630842 (`amoozadeh2024trust`). Os seis itens de confiança (6.1–6.6) são idênticos aos do original (seção 4.2), Likert de 5 pontos, adaptados de Körber (2018).
   - ✅ **Körber (2018)**, IEA 2018, AISC 823, p. 13–30, DOI 10.1007/978-3-319-96074-6_2 (`korber2018theoretical`). Escala completa (19 itens) no GitHub do autor (moritzkoerber/TiA_Trust_in_Automation_Questionnaire); só necessária se o orientador pedir a escala inteira.
   - ✅ **Lee et al. (2025)**, CHI, DOI 10.1145/3706598.3713778 (`lee2025impact`). **Achado:** os itens 4.1, 6.7 e 6.8 (6.9 e 6.10 na v0) vêm do apêndice dele (Q11 a–c, p. 21 do PDF): confiança em fazer a tarefa sem IA, na capacidade da IA e em avaliar a saída da IA, de 1 (not at all confident) a 5 (extremely confident); o #230 adaptou para programação. Resultado: mais confiança na IA → menos pensamento crítico; mais autoconfiança → mais (n = 319). Agora citado direto na metodologia.
   - ✅ **Bo, Wan & Anderson (2025)**, CHI, DOI 10.1145/3706598.3714097 (`bo2025rely`). Definição conferida (seção 2.1): "relying on the AI when it's correct, and relying on yourself when it's not". O *apud* do referencial virou citação direta.
   - ✅ **Prather et al. (2024)**, ICER, p. 469–486, DOI 10.1145/3632620.3671116 (`prather2024widening`). **Lido** (versão arXiv 2405.17739v1, páginas do PDF do arXiv): replicação com 21 estudantes de CS1 resolvendo um problema em C++ com Copilot e ChatGPT, observação, pensar em voz alta e rastreamento ocular.
     - 20 de 21 concluíram, mas metade teve dificuldades metacognitivas; quem já ia bem **acelerou** (ignorava sugestões ruins: "expertise negativa", p. 21), e quem tinha dificuldade terminou com **"ilusão de competência"**, achando que tinha ido melhor do que foi (resumo, p. 1; p. 21).
     - Três dificuldades novas causadas pela IA: *Interruption* (sugestões que interrompem o raciocínio), *Mislead* (a ferramenta leva pelo caminho errado) e *Progression* (avançar sem entender os conceitos) (Tabela 2, p. 9).
     - Quem teve dificuldades aceitou **mais** sugestões do Copilot (Tabela 4, p. 10); menor autoeficácia associada a mais dificuldades (r = 0,55) e maior nota a menos dificuldades novas (r = −0,50) (p. 7–8).
     - **Autorrelato:** um estudante disse não ter usado o Copilot, mas aceitou sugestões; nas entrevistas, vários descreveram um uso da IA que contradizia o que fizeram. Os autores concluem que o autorrelato sobre o uso "pode não ser tão confiável quanto se pensa" (p. 14, 18, 21).
     - Autoeficácia medida com a subescala de autoeficácia do MSLQ (Pintrich et al.), aplicada uma semana depois (p. 6) — alternativa aberta se o original do CPSES não for obtido.
   - ✅ **Macnamara et al. (2024)**, *Cognitive Research: Principles and Implications* 9, art. 46, DOI 10.1186/s41235-024-00572-8 (`macnamara2024does`). Atenção: é artigo **teórico** (perspectiva), não empírico; citar como argumento, não como evidência.
   - ✅ **Shen & Tamkin (2026)**, arXiv 2601.20245 (`shen2026how`). Conferido: experimento randomizado, 52 participantes (26 por grupo), biblioteca Trio de Python; nota no quiz 4,15 pontos menor com IA em 27, "17% ou dois pontos de conceito" (d = 0,738; p = 0,010); sem ganho significativo de tempo; quem delegou tudo aprendeu menos.
   - ✅ **Parasuraman, Sheridan & Wickens (2000)**, IEEE Trans. SMC-A 30(3):286–297, DOI 10.1109/3468.844354 (`parasuraman2000model`).
   - ⚠️ **Ramalingam & Wiedenbeck (1998)** (`ramalingam1998development`): a referência certa é *Journal of Educational Computing Research* 19(4):367–381, DOI 10.2190/C670-Y3C8-LTJ1-CT3P — o #265 cita por engano o *Journal of Engineering Education*. **Itens ainda não obtidos:** o arquivo `artigos baixados/Ramalingam e Wiedenbeck (1998).pdf` é, na verdade, Kukul, Gökçearslan & Günbatar (2017), uma escala nova de 31 itens para o ensino médio (revista turca *Eğitim Teknolojisi Kuram ve Uygulama* 7(1)), não o original. **Decisão (23/11/2026):** como o artigo não foi encontrado, a metodologia cita a escala por *apud* via #265 (Dao, 2026), e o item 4.6 segue com a redação da versão curta. **Resolvido (07/12/2026):** original obtido (`artigos baixados/c670-y3c8-ltj1-ct3p.pdf`). Os itens do 4.5 (v3) correspondem aos itens 12 (projetar de forma modular), 19 a 24 (concluir um projeto, em condições diferentes de ajuda), 20 (só com o manual de referência) e 17 (depurar um programa longo e complexo; no questionário virou "usar um depurador"). O *apud* virou citação direta. O #265 não lista os itens da sua versão curta (só "7 itens, α = 0,87").
   - ✅ **Strunk et al. (2024)**, ICIS 2024 (`strunk2024delegate`), revisão de literatura (26 artigos). Definição conferida (p. 3): "By delegation, we refer to the transferring of rights and responsibilities for execution of a task or decision-making and the associate outcomes to another (either an agentic IS or a human)", atribuída a Baird & Maruping (2021, MISQ 45, 315–342, DOI 10.25300/MISQ/2021/15882). Também define **apoio** (*support*): ajuda sem transferência significativa de responsabilidade — útil para separar "IA ajuda, eu escrevo" de "IA faz" no bloco 3. Fatores-chave incluem confiança nas próprias habilidades, experiência prévia com a tarefa e responsabilização (*accountability*), coerentes com o 2.8(b). O referencial agora cita direto.
   - **Pacotes publicados (conferidos em 23/11/2026):**
     - **#196** (Zenodo 10.5281/zenodo.18220544): questionário completo (5 min). Os 9 itens de mudança usam "Significantly decreased / Slightly decreased / No change / Slightly increased / Significantly increased" e são apresentados em **ordem aleatória**; o item 9 ("Since you first started using AI tools for coding, how has your reliance on them for your coding tasks changed?") é a fonte exata do 5.1, e o 10 (exemplo concreto, aberto) do 5.5. Bloco 5 confere com o original.
     - **#448** (Zenodo 10.5281/zenodo.18616305): questionário pré-entrevista. Política da organização com opções "Yes, there is a policy and it supports the usage / ... doesn't support the usage / No, there is no policy / I do not know / Prefer not say" (o 7.5 não tem "Não sei" nem "Não há política"); nível autoavaliado em 5 níveis (Novice, Advanced beginner, Intermediate, Experienced, Highly experienced); prompts por dia; tarefas em que busca ajuda (requisitos, código, testes, documentação).
     - **#249** (aireli.hasel.dev, pacote de replicação): perguntas embutidas nos dados exportados. Frequência de uso de IA por finalidade ("to generate new code for you", "to let the AI explain existing code to you", "to fix errors in the code for you"); experiência profissional e fora do trabalho separadas, em anos; depois de cada tarefa, "How confident are you after this task, that you could complete another change in this same code base?", com 5 pontos rotulados: Not at all / Slightly / Moderately / Very / Extremely confident (os mesmos de Lee et al., 2025). Os nomes de personas no site (AI-Steered, Understanding-Gated, Self-Sufficient) são os grupos finais; as características (*Instant AI Developer*, *AI Withdrawal Frustration*) aparecem só como códigos.
     - **#158** (figshare 10.6084/m9.figshare.31937322): **o questionário completo não está no pacote**; há só um gráfico com rótulos curtos de 13 itens Likert (Q33–Q44, ex.: "Understand First", "Spot Wrong AI", "No-AI Transfer", "Reduced Understanding", "Accept When Unsure"). A redação exata dos itens fica limitada ao que o artigo cita (Q35, Q44 etc.).
3. Leitura dirigida dos complementares. #118, #336, #317, #334, #38, #538, #550, #93, #539, #265, #158 e #192 feitos (todos os 12).
4. ~~Fechar a versão limpa do questionário~~ (feito: v1 em 23/11, v2 em 28/11 com o item 7.6, **v3 em 02/12 enxugada para 40 perguntas**). Levar a `questionario_v3.md` ao orientador.
5. Confirmar com o orientador a necessidade de CEP e o número mínimo de referências.
6. ~~Piloto com 5 a 10 pessoas.~~ Não houve piloto; as traduções sem validação entraram nas limitações.

## Etapas do TCC

1. Definir critérios de inclusão/exclusão. ✅
2. Triagem por título e resumo (645 registros). ✅ Pré-classificação feita com apoio de IA e aplicada sem revisão caso a caso; a revisão humana ficou nos 20 selecionados (registrado na metodologia e nas limitações, 07/12/2026).
3. Segunda filtragem: 20 artigos para leitura (8 base + 12 complementares). ✅
4. Leitura do texto completo e extração em matriz. 🔄 Base concluída (8 de 8). Complementares: 12 de 12 (#118, #336, #317, #334, #38, #538, #550, #93, #539, #265, #158, #192). ✅
5. Montagem do questionário a partir da matriz. 🔄 Versão 0 em `questionario_v0.md`, com 8 blocos (0–7); **versão atual: `questionario_v3.md` (02/12/2026), 40 perguntas e 48 respostas**, mais 1 checagem de atenção. Versão limpa para o orientador: `questionario_v1.md` (23/11/2026) e **`questionario_v2.md` (28/11/2026), com o item 7.6 (anos na graduação)**; sem cortes até o piloto.
   - Texto do TCC em `latex-template/` atualizado com essas decisões (resumo, referencial, trabalhos relacionados e metodologia).
6. Aprovação ética (CEP/Plataforma Brasil) ou dispensa — confirmar com orientador.
7. ~~Teste piloto (5 a 10 pessoas).~~ Não houve piloto separado: a v3 foi aplicada direto à amostra final.
8. Aplicação e análise. ✅ Coleta de 02 a 07/12/2026 pelo Prisma (17 participantes, todos passaram na checagem); análise em `analise/analise.py`; capítulo de resultados em rascunho. Falta a análise temática da 5.4 (ver "O que falta").
