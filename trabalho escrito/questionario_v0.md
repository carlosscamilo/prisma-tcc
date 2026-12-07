# Questionário — versão 0 (esqueleto)

> Versão limpa para o orientador: `questionario_v3.md` (02/12/2026), enxugada para 40 perguntas e 48 respostas; v1 e v2 ficam como histórico. Itens marcados **[saiu na v3]** foram cortados. A v3 renumera os itens: neste arquivo (v0) → v3: 2.5→2.3, 2.6→2.4, 2.7→2.5, 2.8→2.6, 2.9→2.7; 4.6→4.5; 5.4→5.3, 5.5→5.4; 6.4→6.1, 6.6→6.2, 6.9→6.3. Este arquivo continua como registro das fontes.

Rascunho de trabalho. Cada item indica a fonte e a página para conferir. Itens marcados **[pendente]** ainda dependem da leitura dos outros artigos ou de buscar a escala original.

Traduções feitas por mim, ainda não validadas. Escalas adaptadas de outros idiomas pedem tradução e retrotradução ou, no mínimo, revisão por duas pessoas e teste piloto (etapa 7 do `tcc.md`).

**Ferramenta de referência:** em vários itens aparece **[ferramenta]**. Na aplicação, substituir pela ferramenta que a pessoa indicar como a que mais usa no bloco 1. Assim o respondente pensa numa ferramenta concreta, como fizeram o #536 e o #492.

---

## Bloco 0 — Elegibilidade e consentimento

- TCLE (texto a definir com o orientador e o CEP).
- Filtro: "Você já usou alguma ferramenta de IA para escrever ou alterar código?" (Sim / Não → encerra).

## Bloco 1 — Perfil de uso

Só as perguntas necessárias para direcionar o resto do questionário. O restante do perfil fica no bloco 7, no fim, como recomendou o piloto do #334 (p. 3): dados demográficos no fim dão destaque às perguntas centrais.

| # | Pergunta | Opções | Fonte |
|---|---|---|---|
| 1.1 | Você é: | Estudante de graduação / Estudante de pós / Profissional / Estudante e profissional | — |
| 1.2 | Quais ferramentas de IA você usa para programar? (múltipla) | Autocomplete (ex.: Copilot inline) / Chat (ChatGPT, Claude, Gemini) / IDE com agente (Cursor, Copilot agent mode, Windsurf) / Agente de terminal (Claude Code, Codex CLI, Gemini CLI) / Outra | Adaptado de #466, A.2(2), p. 9; #492, Q12, p. 18. Lista atualizada para incluir agentes. Define quem vê o item 2.7 |
| 1.3 | Qual delas você mais usa? | (uma das marcadas) — vira a [ferramenta] dos próximos blocos | — |
| 1.4 | Com que frequência você usa IA para programar? | Raramente (menos de 1×/mês) / Mensalmente / Semanalmente / Diariamente / Em quase toda tarefa | Adaptado de #466, A.2(3), p. 9; #492, Q13, p. 18. Mede **uso**, não delegação (distinção do #334, p. 2). Uso relatado × telemetria: correlação moderada, ρ = 0,37 (#334, p. 4); uso relatado × comportamento observado: τ = 0,35 (#550, p. 13); uso relatado × medido: ρ = 0,44 (#93, p. 72). Hipótese para a análise: maior frequência associada a delegação mais profunda — no #550, quem relatou mais uso pediu mais código pronto (τ = 0,45) |

## Bloco 2 — Profundidade de delegação

| # | Pergunta | Opções | Fonte |
|---|---|---|---|
| 2.1 | Ao resolver uma tarefa de programação, qual frase descreve melhor seu jeito mais comum de trabalhar? | Trabalho sozinho, sem IA / Começo sozinho e uso IA se travar / Misturo trabalho próprio e IA o tempo todo / Começo pela IA e assumo se precisar / Deixo a IA fazer e só confiro o resultado | Adaptado de #492, Q10, p. 18. Era pergunta de perfil lá; aqui é a medida central de delegação. #550 (p. 9–10): o padrão observado em estudantes foi "começar sozinho e delegar depois de travar" (ninguém submeteu código gerado na primeira tentativa), mas 73,9% acabaram pedindo a solução completa |
| 2.2 | Qual modo de uso da IA você mais usa? | Autocomplete (a IA completa enquanto eu digito) / Seleção (escrevo e peço para a IA melhorar trechos) / Conversa (descrevo a tarefa e recebo o código pronto) / Agente supervisionado (o agente edita arquivos e executa comandos, e eu acompanho e aprovo cada passo) / Agente com autonomia (passo a tarefa e as restrições e deixo o agente seguir, revisando só no fim) | Níveis 1–3 de #492, Tabela 1, p. 4 (baseados em Treude & Gerosa 2025). Níveis 4–5 acrescentados para cobrir agentes. Definição de agente do #118, p. 3–4: "usa ferramentas, executa comandos, observa o retorno do ambiente e planeja", ao contrário do copilot, que "não está no comando". O nível 5 corresponde ao perfil "delegação por continuação" do #336 (9,5% das sessões, p. 9), e o #448 (p. 3–4) separa "entregar" de "perder o controle". #265 (Tabela 2, p. 3–4): três modos de uso de um agente em sala — gerar código, pedir explicação e autonomia do agente em vários arquivos, este "o mais poderoso, mas o menos transparente" |
| 2.3 | **[saiu na v3]** Em média, que parte do código gerado pela IA você mantém sem reescrever? | 0% / 25% / 50% / 75% / 100% | #466, A.2(7), p. 9 |
| 2.4 | **[saiu na v3]** Quando você usa IA numa tarefa de programação, quem costuma fazer cada etapa? (a) Entender o código ou o problema; (b) Planejar a solução; (c) Escrever o código; (d) Depurar; (e) Verificar se o resultado está correto | Para cada etapa: Só eu / Mais eu que a IA / Dividido / Mais a IA que eu / Só a IA | Etapas de #249, p. 5 (entender, planejar, executar), com verificação separada como os autores sugerem (p. 8). Escala inspirada na atribuição de #492, p. 21. Mede **o que** se delega, não só quanto. Hipótese: estudantes e juniores verificam menos (e) que profissionais experientes — no #192 (p. 9–10) um sênior gastava 60–70% do tempo validando a saída da IA e um júnior cerca de 3% ("normalmente confio na IA"); ver também #539 |
| 2.5 | Com que frequência você pede à IA para resolver antes de tentar entender o problema por conta própria? | Nunca / Raramente / Às vezes / Frequentemente / Sempre | Característica *Instant AI Developer* de #249, Tabela 1, p. 7 — o sinal mais forte de dependência excessiva no estudo (p. 8). #538 (p. 1–2, 9): receber o código pronto sem se engajar leva à "ilusão de aprendizagem" e ao pior desempenho sem IA. #550 (p. 11): pedidos de explicação foram só 6,8% das interações |
| 2.6 | Quando a tarefa envolve um código ou uma tecnologia que você não conhece, você delega à IA... | Bem menos / Menos / O mesmo / Mais / Bem mais | #230, p. 8–9: a delegação muda com a familiaridade; juniores oscilam entre dependência e evitação no desconhecido |
| 2.7 | Quando você usa um agente, com que frequência você: (a) define restrições explícitas (ex.: "não altere X", "se der erro, pare e me pergunte"); (b) usa arquivos de regras ou de contexto (AGENTS.md, CLAUDE.md, regras do Cursor); (c) pede um plano antes da implementação; (d) deixa o agente decidir ("você decide") | Nunca / Raramente / Às vezes / Frequentemente / Sempre, por subitem. Mostrar só a quem marcou agente no item 1.2 | #336, p. 8 (especificação de comportamento e arquivos de plano como forma de controle). Subitem (b): #317, p. 18 recomenda arquivo de regras (CLAUDE.md). Liga-se à dimensão de controle do #448. O subitem (d) é invertido em relação aos outros |
| 2.8 | Com que frequência você deixa de usar IA numa tarefa porque: (a) essa tarefa faz parte do que considero meu trabalho ou meu ofício; (b) sou eu quem responde pelo resultado e não teria como verificar o que a IA fez; (c) meu time, meus professores ou meus colegas veem mal o uso de IA | Nunca / Raramente / Às vezes / Frequentemente / Sempre, por subitem | *Selective Delegation Framework* do #334 (Fig. 1, p. 4; p. 6–8): identidade, responsabilização e dinâmicas sociais. Mede os motivos para **não** delegar |
| 2.9 | Com que frequência você usa IA numa tarefa principalmente porque é esperado que você use (pela empresa, pelo time ou pelos professores)? | Nunca / Raramente / Às vezes / Frequentemente / Sempre | Espelho do 2.8: mede a pressão **para** usar. #192 (p. 6): 56% dos profissionais de empresas "AI-first" sentem a política como pressão normativa ("nossa empresa tem a política de usar IA todos os dias"; não usar é visto como "ficar para trás"). Permite separar delegação por escolha de delegação por norma |

## Bloco 3 — Tipo de tarefa

Matriz: para cada tarefa, quanto você delega à IA?
Escala: Não faço essa tarefa / Faço sem IA / IA ajuda, eu escrevo / Divido com a IA / IA faz, eu reviso / IA faz, eu não reviso.

As etapas do ciclo usadas pelo #158 (Q10–Q14, p. 9: requisitos, código inicial, refatoração, testes e erros, implantação) batem com os itens 3.1, 3.4, 3.5, 3.6–3.7 e 3.8.

| # | Tarefa | Fonte |
|---|---|---|
| 3.1 | Entender o problema ou os requisitos | #312, Tabela 6, p. 13 |
| 3.2 | Planejar a solução ou decidir a arquitetura | #312, p. 15 (lacuna: só 3 estudos com iniciantes). Tarefa de "escolha do código", central no TCC. Absorve brainstorming (#312, Tabela 6) |
| 3.3 | Entender código existente do projeto | #466, A.2(6); #336, categoria Perguntar (19,2%) |
| 3.4 | Escrever código novo | #466, A.2(6); #336, categoria Escrever código (34,5%); #317, Tabela 1, p. 6 (funcionalidade: 26,8% dos PRs de agente) |
| 3.5 | Modificar ou refatorar código existente (incluindo ajustar estilo e padrões do projeto) | #466, A.2(6). Absorve traduzir/migrar. #317, p. 6–7: refatoração (24,9% × 14,9%) e estilo (7,5% × 1,8%) são mais delegados ao agente |
| 3.6 | Depurar e corrigir erros | #466, A.2(6); #336, categoria Relatar falha (24,0%); #317, p. 6 (31,0%). Absorve erros de sintaxe (#312, p. 17) |
| 3.7 | Escrever testes e verificar se o código funciona | #466, A.2(6); #336, categoria Validar (4,0%); #317, p. 7 (testes: 18,8% dos PRs de agente × 4,5% dos humanos). Absorve code review (#466, Fig. 2b) |
| 3.8 | Configurar ambiente e executar comandos (dependências, git, servidor) | Nova. #336, categoria Delegar operações (16,5%); #118, p. 4 (executar comandos é o que distingue o agente); #317, p. 6 (build, CI e dependências) |
| 3.9 | Escrever documentação | #466, p. 4–5; #317, p. 7 (22,1% × 14,0%) |
| 3.10 | Aprender um conceito ou uma tecnologia nova | #466, p. 5; #312, p. 16 (40% dos estudos). Absorve busca de informação (#312, p. 15) |

Reduzida de 14 para 10 tarefas com base na taxonomia de intenções do #336 (7 categorias, p. 6–7). "Completar código enquanto digito" saiu porque é um modo de uso, já coberto pelo item 2.2.

Conferido com o #317: todas as categorias de PRs de agente estão cobertas. **[pendente]** comparar com as categorias de Sergeyuk et al. (2025), citado no #466.

## Bloco 4 — Autonomia percebida sem IA

| # | Pergunta | Formato | Fonte |
|---|---|---|---|
| 4.1 | Quão confiante você está na sua capacidade de completar tarefas de programação sem IA? | Nada confiante / Um pouco confiante / Moderadamente confiante / Muito confiante / Extremamente confiante (1–5) | #230, Fig. 3d, p. 8 ("Confidence in ability to complete coding tasks without GenAI"). Item central do bloco; no #230 caiu de 3,9 para 3,3 nos juniores depois de uma tarefa com agente. **Fonte original:** Lee et al. (2025, CHI), apêndice, Q11(a): "How confident are you in your ability to do this task without GenAI?", 1 (not at all confident) a 5 (extremely confident); o #230 adaptou para tarefas de programação |
| 4.2 | Sem IA, eu conseguiria: (a) entender um código que não escrevi; (b) planejar a solução de um problema; (c) escrever o código; (d) encontrar e corrigir erros | 1 (discordo totalmente) a 5 (concordo totalmente), por etapa | Etapas de #249, p. 5 — espelha o item 2.4 para comparar o que se delega com o que se acha que conseguiria fazer sozinho |
| 4.3 | Quando a ferramenta de IA fica indisponível, eu me sinto travado ou frustrado para continuar a tarefa. | 1 a 5 | Característica *AI Withdrawal Frustration* de #249, Tabela 1, p. 7; relato de J2 em #230, p. 9 ("Copilot was down…") |
| 4.4 | Quando a IA termina uma tarefa, consigo explicar o que ela mudou e por quê. | 1 (discordo totalmente) a 5 (concordo totalmente) | #118, p. 11 (55% entenderam melhor o que o Copilot fez do que o que o agente fez); "autoria sem compreensão" do #230; "dívida de conhecimento" do #38 (p. 1–2), acumulada quando o agente faz mudanças que a pessoa não entende; "ilusão de aprendizagem" do #538 (p. 1–2). #265 (p. 7): equipe criou a regra "nenhum código entra no branch principal sem que pelo menos um membro consiga explicá-lo". Mede se a delegação mantém a compreensão. #158 (Q44, p. 9–10): item quase igual ("depois de usar IA, consigo explicar por que a solução funciona e os conceitos envolvidos"), 75,7% concordaram — referência para comparar |
| 4.5 | **[saiu na v3]** Com IA, consigo fazer tarefas de programação que não conseguiria fazer sozinho. | 1 (discordo totalmente) a 5 (concordo totalmente) | #118, p. 11 (4,25 de 5 com o agente). Contraponto do 4.1: alto aqui e baixo no 4.1 sugere dependência. Candidato a corte se o questionário ficar longo |
| 4.6 | Sem ajuda de IA, quais destas atividades você conseguiria fazer hoje? (múltipla) | Projetar a estrutura de classes ou módulos de um programa / Usar um depurador para encontrar um erro / Desenvolver um programa ou projeto completo, do início ao fim / Resolver um problema consultando só a documentação / Nenhuma dessas | Adaptado do CPSES (Ramalingam & Wiedenbeck, 1998, *Journal of Educational Computing Research* 19(4):367–381, DOI 10.2190/C670-Y3C8-LTJ1-CT3P; o #265 cita por engano o *Journal of Engineering Education*), na versão curta de 7 itens do #265 (p. 5–6; α = 0,87): itens 2 (projeto de classes), 4 (ferramentas de depuração), 5 (projeto completo) e 6 (documentação de API), os que não se sobrepõem ao 4.2. Múltipla escolha por decisão do TCC: mais rápida de responder, mas não gradua a confiança e não permite calcular o α; na análise, usar a contagem de atividades marcadas (0–4). Redação baseada na versão curta do #265 (Tabela 4, p. 6), citada como *apud*. **[pendente]** conferir os itens no original (artigo não obtido: tentar Portal CAPES ou COMUT da biblioteca). Alternativa aberta, se o original não for obtido: subescala de autoeficácia do MSLQ (Pintrich et al.), usada por Prather et al. (2024, p. 6 do arXiv) com estudantes de programação |
| 4.x | **[saiu na v3]** Se você tivesse que parar de usar IA para programar a partir de amanhã, o que aconteceria com seu trabalho ou estudo? | Aberta | Adaptado de #466, A.2(16), p. 9 |

**Limitação a registrar no TCC:** o bloco 4 mede autonomia **percebida**, que pode não corresponder à capacidade real. No #538 (p. 14), entre estudantes que só recebiam o código pronto da IA, a capacidade percebida não se correlacionou com o desempenho real sem IA (ρ = 0,16, não significativo); com uma técnica que exigia engajamento, a correlação foi moderada (ρ = 0,26). Ou seja, quem mais delega sem se engajar pode superestimar a própria autonomia. Considerar isso ao interpretar associações entre os blocos 2–3 e o bloco 4.

## Bloco 5 — Mudança percebida

Formato comum dos itens fechados: "Desde que começou a usar IA para programar, ___" — Diminuiu muito / Diminuiu um pouco / Não mudou / Aumentou um pouco / Aumentou muito. Mesmo formato do survey do #196 (p. 4). Conferido no questionário original do #196 (Zenodo): o 5.1 traduz o item 9 e o 5.5 o item 10. **Os itens fechados (5.1–5.4) são apresentados em ordem aleatória**, como no #196, para reduzir o efeito de um item sobre o seguinte; a pergunta aberta 5.5 fica sempre por último.

| # | Pergunta | Formato | Fonte |
|---|---|---|---|
| 5.1 | Desde que começou a usar IA para programar, sua dependência dessas ferramentas... | Diminuiu muito → Aumentou muito | #196, p. 4, 6 (61,3% dos profissionais disseram que aumentou) |
| 5.2 | Desde que começou a usar IA, sua capacidade de programar **sem** ajuda de IA... | Diminuiu muito → Aumentou muito | Mesmo formato do #196; conteúdo próprio, ligado ao bloco 4 |
| 5.3 | **[saiu na v3]** Desde que começou a usar IA, sua habilidade de, **sem ajuda de IA**: (a) entender código que não escreveu; (b) planejar a solução; (c) escrever código do zero; (d) encontrar e corrigir erros | Diminuiu muito → Aumentou muito, por habilidade | Etapas de #249 (p. 5), no formato do #196. "Sem ajuda de IA" evita a ambiguidade vista no #93 (p. 73): a habilidade percebida subiu muito (r = 1,00) sem mudança na produção, sem separar habilidade com e sem IA. #312 (p. 21, 27) aponta como lacuna os efeitos sobre leitura de código e sobre a confiança na própria intuição |
| 5.4 | Desde que começou a usar IA, o quanto você sente que aprende com os problemas que resolve no dia a dia (por exemplo, por que uma solução funciona, APIs e padrões novos)... | Diminuiu muito → Aumentou muito | Aprendizagem incidental do #38 (p. 1): conhecimento adquirido como subproduto do esforço de resolver problemas, que se perde quando o agente entrega a solução pronta. Formato do #196. "Sente que aprende" deixa explícito que é percepção |
| 5.5 | Como seu jeito de programar mudou desde que começou a usar IA? Dê um exemplo concreto. | Aberta | #466, A.2(15), p. 9; #196, p. 4 (pede um exemplo específico). Fica por último no bloco, depois dos itens fechados |

**Limitação a registrar no TCC:** no #196, metade dos profissionais disse que nada mudou em edição, reuso e troca de contexto, enquanto a telemetria de dois anos mostrou mudanças claras. Macnamara et al. (2024), citado no #38, indicam que a perda de habilidade com IA pode ocorrer sem que a pessoa perceba. As respostas do bloco 5 devem ser tratadas como **percepção de mudança**, não como medida de mudança. Pedir exemplos concretos (5.5) e perguntar sobre comportamentos (blocos 2 e 3) ajuda a reduzir o problema, mas não resolve. Perguntas sobre frequência de comportamento têm validade moderada: ρ = 0,37 com telemetria no #334, τ = 0,35 com comportamento observado no #550 e ρ = 0,44 com o uso medido no #93. No #93, a habilidade percebida subiu muito enquanto a produção não mudou.

**[pendente]** conferir o questionário completo do #196 no Zenodo (10.5281/zenodo.18220544) e os itens de Butler et al. (2024), estudo de diário sobre mudança de crenças citado no #466.

## Bloco 6 — Confiança e dependência

Escala de confiança de 6 itens de Amoozadeh et al. (2024), usada pelo #536 (Tabela 2, p. 6). **Conferida no original** (Amoozadeh et al., 2024, SIGCSE, DOI 10.1145/3626252.3630842, seção 4.2): mesmos seis itens, Likert de 5 pontos, adaptados de Körber (2018), um item por dimensão de confiança; o #536 só trocou "the system" por "GitHub Copilot". Likert 1 (Discordo totalmente) a 5 (Concordo totalmente). Adaptada de uma escala de confiança em automação (Körber, 2018).

| # | Item (tradução provisória) | Original |
|---|---|---|
| 6.1 | **[saiu na v3]** Confio nas respostas da [ferramenta]. | I trust GitHub Copilot's output. |
| 6.2 | **[saiu na v3]** O que a [ferramenta] produz é tão bom quanto o que uma pessoa muito competente produziria. | The output GitHub Copilot produces is as good as that which a highly competent person could produce. |
| 6.3 | **[saiu na v3]** Sei o que vai acontecer na próxima vez que eu usar a [ferramenta], porque entendo como ela se comporta. | I know what will happen the next time I use GitHub Copilot because I understand how it behaves. |
| 6.4 | Acredito no que a [ferramenta] produz mesmo quando não tenho certeza de que está correto. | I believe the output of GitHub Copilot even when I don't know for certain that it is correct. |
| 6.5 | **[saiu na v3]** Tenho preferência pessoal por usar a [ferramenta] nas minhas tarefas. | I have a personal preference for using GitHub Copilot for my tasks. |
| 6.6 | De modo geral, confio na [ferramenta]. | Overall, I trust GitHub Copilot. |
| 6.A | Checagem de atenção: para mostrar que está lendo com atenção, marque "Concordo" nesta linha. | — (não é item de conteúdo; quem errar é excluído da análise; #192, p. 3) |

O item 6.4 é o mais próximo de dependência excessiva: confiar sem verificar. O #158 (Q35, p. 9) tem item equivalente ("às vezes aceito a saída da IA mesmo sem ter certeza"): 33,3% concordaram.

**Confiança na própria avaliação** (#230, Fig. 3c–e, p. 8; fonte original: Lee et al., 2025, CHI, apêndice, Q11(b) e (c), p. 21 do PDF). Escala: Nada confiante / Um pouco confiante / Moderadamente confiante / Muito confiante / Extremamente confiante (1–5), com os cinco pontos rotulados como no original (Lee et al., 2025: "not at all / slightly / moderately / very / extremely confident"; mesmos rótulos no pacote do #249).

| # | Item | Original |
|---|---|---|
| 6.9 | Quão confiante você está na sua capacidade de avaliar o código que a IA produz? | Confidence in evaluating the output that AI produces for coding |
| 6.10 | **[saiu na v3]** Quão confiante você está na capacidade da IA de ajudar a completar tarefas de programação? | Confidence in the ability of GenAI to help complete coding |

O 6.10 sobrepõe-se em parte à escala de 6 itens; decidir no piloto se fica.

**Opcional — atribuição de responsabilidade** (#492, Fig. 12, p. 21). Escala: Totalmente minha / Mais minha que nossa / Totalmente nossa / Mais da IA que nossa / Totalmente da IA. O artigo mostra que essa atribuição muda com o nível de autonomia, então pode ajudar a validar o bloco 2.

| # | Item | Original |
|---|---|---|
| 6.7 | **[saiu na v3]** Se o código tiver erros, a responsabilidade seria ___. | If the code contains errors, ___ would be responsible. |
| 6.8 | **[saiu na v3]** O resultado das minhas tarefas de programação se deve principalmente a contribuições ___. | I feel that the outcome of this coding task is largely due to ___ contributions. |

## Bloco 7 — Perfil complementar

Movido do bloco 1 para o fim (#334, p. 3).

| # | Pergunta | Opções | Fonte |
|---|---|---|---|
| 7.1 | Há quantos anos você programa (estudo ou trabalho)? | <1 / 1–2 / 3–5 / 6–10 / >10 | Adaptado de #466, A.1(3), p. 9 |
| 7.2 | Se trabalha com software, há quantos anos? | Não trabalho / <2 / 2–5 / 6–10 / >10 | Adaptado de #466, A.1(3), p. 9. O corte de 2 anos separa iniciantes, seguindo a definição usada no #312 (p. 3–4) |
| 7.3 | Como você avalia seu nível em programação? | Iniciante / Intermediário / Avançado / Especialista (com descrição curta de cada nível) | Adaptado de #492, Q8, p. 18 |
| 7.4 | Há quanto tempo você usa IA para programar? | <6 meses / 6–12 meses / 1–2 anos / >2 anos | — (necessário para interpretar o bloco 5) |
| 7.5 | Qual é a posição da sua empresa ou instituição de ensino sobre o uso de IA para programar? | Proíbe / Restringe / Não há política ou é neutra / Incentiva / Exige / Não sei | Adaptado de #230, Fig. 3a, p. 8. O #230 mostra que a política da organização limita a delegação antes da preferência individual; o #334 (p. 7–8) mostra o mesmo efeito do incentivo da empresa; o #192 (p. 1, 6) descreve políticas "AI-first" que exigem o uso diário (opção "Exige"). "Não sei" e "não há política" seguem o #448 (questionário pré-entrevista no Zenodo): estudantes e recém-contratados muitas vezes desconhecem a regra; "Não sei" fica fora da escala ordinal na análise |
| 7.6 | *(só para estudantes de graduação)* Há quantos anos você está na graduação, contando o ano atual? | 1 ano / 2 anos / 3 anos / 4 anos / 5 anos / 6 anos ou mais | Adaptado de #492, pré-questionário, Q4 (Tabela 4, p. 17 do PDF): "How many years have you been in university/college (including current year)?", mesmas opções. Contar anos, e não o período, evita o problema de alunos desperiodizados e de cursos com 8 ou 10 semestres. Para a análise por nível: o #539 (p. 6–7) separou novatos (2º–3º ano) de experientes (4º ano e pós), e só os experientes perceberam os erros da IA; o #158 (p. 8) comparou graduação e pós; Prather et al. (2024) mostram que o efeito da IA depende do nível |

---

## Próximos passos

1. ~~Ler #230, #448 e #249 para fechar o item 2.4 e a definição de dependência.~~ Feito: itens 7.5 (antigo 1.9), 2.4–2.6, 4.1–4.3, 6.9–6.10.
2. ~~Ler #118 e #336 para validar os níveis do item 2.2 e as tarefas do bloco 3.~~ Feito (leitura dirigida): níveis 4–5 do 2.2 reescritos, bloco 3 reduzido para 10 tarefas, itens novos 2.7, 4.4 e 4.5.
3. Buscar as escalas e pacotes originais: Amoozadeh et al. (2024), Körber (2018), autoeficácia em programação, pacote AIRELI (aireli.hasel.dev), pacote do #448 no Zenodo, questionário do #158 no figshare (10.6084/m9.figshare.31937322; itens Q16–Q26 de verificação).
4. ~~Ler #196 e #312 (limitação do autorrelato e lacuna).~~ Feito: bloco 5 reorganizado; tarefas do bloco 3 completadas; corte de 2 anos para iniciantes no item 7.2 (antigo 1.3).
5. ~~Cortar itens antes do piloto.~~ Decidido não cortar antes do piloto (52 perguntas e 67 respostas); **revisto em 02/12/2026: cortados 12 itens repetidos ou fora da pergunta de pesquisa, ficando 40 perguntas e 48 respostas (v3)**, mais 1 item de checagem de atenção (cerca de 15 min); o piloto mede o tempo e sinais de fadiga (abandono por bloco e respostas em linha reta nos últimos blocos). O #158 (p. 10), com 47 perguntas, suspeitou de fadiga e recomendou instrumentos mais curtos. Por isso o bloco 6 tem um item de checagem de atenção (6.A), como no #192 (p. 3).
7. Leitura dirigida do #317 e do #334 feita: tarefas 3.5 e 3.7 ajustadas, item 2.8 novo, perfil dividido entre os blocos 1 e 7.
6. Levar este esqueleto ao orientador.
