# Questionário — versão 2

**TCC:** delegação a agentes de IA em programação e autonomia percebida para programar sem IA
**Versão:** 2, para revisão do orientador (28/11/2026). Muda em relação à versão 1: novo item 7.6 (anos na graduação).
**Público:** estudantes de computação e profissionais de software que já usaram IA para escrever ou alterar código
**Aplicação:** formulário *online*, uma única vez, anônimo
**Tempo estimado:** cerca de 15 minutos (a confirmar no piloto)

Esta versão mostra o questionário como o respondente vai vê-lo. As fontes de cada item, com página, estão no arquivo de trabalho (`questionario_v0.md`) e na matriz de extração. No fim deste documento há um resumo da origem dos blocos e as decisões que dependem do orientador.

**Tamanho:** 8 blocos (0 a 7), 52 perguntas e 67 respostas, contando cada subitem e o filtro. Sem os dois itens opcionais (6.9 e 6.10), são 50 perguntas e 65 respostas. Há ainda 1 item de checagem de atenção. Duas perguntas são abertas.

**Ferramenta de referência:** onde aparece **[ferramenta]**, o formulário mostra a ferramenta que a pessoa indicou como a mais usada no item 1.3.

**Lógica do formulário:**
- Quem responde "Não" no filtro (0.2) é encerrado.
- O item 2.7 só aparece para quem marcou "IDE com agente" ou "Agente de terminal" no item 1.2.
- Os itens 5.1 a 5.4 aparecem em ordem aleatória; o 5.5 vem sempre por último.
- O item 7.6 só aparece para quem marcou "Estudante de graduação" ou "Estudante e profissional" no item 1.1.
- Quem errar a checagem de atenção (6.A) é excluído da análise.

---

## Bloco 0 — Elegibilidade e consentimento

**0.1** Termo de Consentimento Livre e Esclarecido. *(Texto a definir com o orientador e conforme a decisão sobre o CEP.)*
- Li e concordo em participar / Não concordo *(encerra)*

**0.2** Você já usou alguma ferramenta de inteligência artificial para escrever ou alterar código?
- Sim / Não *(encerra)*

---

## Bloco 1 — Perfil de uso

**1.1** Você é:
- Estudante de graduação
- Estudante de pós-graduação
- Profissional
- Estudante e profissional

**1.2** Quais ferramentas de IA você usa para programar? *(marque todas que se aplicam)*
- Autocompletar (ex.: sugestões do Copilot enquanto digita)
- Conversa (ex.: ChatGPT, Claude, Gemini)
- IDE com agente (ex.: Cursor, modo agente do Copilot, Windsurf)
- Agente de terminal (ex.: Claude Code, Codex CLI, Gemini CLI)
- Outra: ____

**1.3** Qual delas você mais usa? *(uma das marcadas no 1.2)*

**1.4** Com que frequência você usa IA para programar?
- Raramente (menos de uma vez por mês) / Mensalmente / Semanalmente / Diariamente / Em quase toda tarefa

---

## Bloco 2 — Profundidade da delegação

**2.1** Ao resolver uma tarefa de programação, qual frase descreve melhor seu jeito mais comum de trabalhar?
- Trabalho sozinho, sem IA
- Começo sozinho e uso IA se travar
- Misturo trabalho próprio e IA o tempo todo
- Começo pela IA e assumo se precisar
- Deixo a IA fazer e só confiro o resultado

**2.2** Qual modo de uso da IA você mais usa?
- Autocompletar: a IA completa enquanto eu digito
- Seleção: escrevo e peço para a IA melhorar trechos
- Conversa: descrevo a tarefa e recebo o código pronto
- Agente supervisionado: o agente edita arquivos e executa comandos, e eu acompanho e aprovo cada passo
- Agente com autonomia: passo a tarefa e as restrições e deixo o agente seguir, revisando só no fim

**2.3** Em média, que parte do código gerado pela IA você mantém sem reescrever?
- 0% / 25% / 50% / 75% / 100%

**2.4** Quando você usa IA numa tarefa de programação, quem costuma fazer cada etapa?
*Escala para cada etapa: Só eu / Mais eu que a IA / Dividido / Mais a IA que eu / Só a IA*
- (a) Entender o código ou o problema
- (b) Planejar a solução
- (c) Escrever o código
- (d) Depurar
- (e) Verificar se o resultado está correto

**2.5** Com que frequência você pede à IA para resolver antes de tentar entender o problema por conta própria?
- Nunca / Raramente / Às vezes / Frequentemente / Sempre

**2.6** Quando a tarefa envolve um código ou uma tecnologia que você não conhece, você delega à IA...
- Bem menos / Menos / O mesmo / Mais / Bem mais

**2.7** *(só para quem usa agentes)* Quando você usa um agente, com que frequência você:
*Escala para cada item: Nunca / Raramente / Às vezes / Frequentemente / Sempre*
- (a) define restrições explícitas (ex.: "não altere X", "se der erro, pare e me pergunte")
- (b) usa arquivos de regras ou de contexto (ex.: AGENTS.md, CLAUDE.md, regras do Cursor)
- (c) pede um plano antes da implementação
- (d) deixa o agente decidir ("você decide")

**2.8** Com que frequência você deixa de usar IA numa tarefa porque:
*Escala para cada item: Nunca / Raramente / Às vezes / Frequentemente / Sempre*
- (a) essa tarefa faz parte do que considero meu trabalho ou meu ofício
- (b) sou eu quem responde pelo resultado e não teria como verificar o que a IA fez
- (c) meu time, meus professores ou meus colegas veem mal o uso de IA

**2.9** Com que frequência você usa IA numa tarefa principalmente porque é esperado que você use (pela empresa, pelo time ou pelos professores)?
- Nunca / Raramente / Às vezes / Frequentemente / Sempre

---

## Bloco 3 — Delegação por tipo de tarefa

Para cada tarefa, quanto você delega à IA?
*Escala: Não faço essa tarefa / Faço sem IA / A IA ajuda, eu escrevo / Divido com a IA / A IA faz, eu reviso / A IA faz, eu não reviso*

| # | Tarefa |
|---|---|
| 3.1 | Entender o problema ou os requisitos |
| 3.2 | Planejar a solução ou decidir a arquitetura |
| 3.3 | Entender código existente do projeto |
| 3.4 | Escrever código novo |
| 3.5 | Modificar ou refatorar código existente (incluindo ajustar estilo e padrões do projeto) |
| 3.6 | Depurar e corrigir erros |
| 3.7 | Escrever testes e verificar se o código funciona |
| 3.8 | Configurar ambiente e executar comandos (dependências, git, servidor) |
| 3.9 | Escrever documentação |
| 3.10 | Aprender um conceito ou uma tecnologia nova |

---

## Bloco 4 — Autonomia percebida sem IA

**4.1** Quão confiante você está na sua capacidade de completar tarefas de programação sem IA?
- Nada confiante / Um pouco confiante / Moderadamente confiante / Muito confiante / Extremamente confiante

**4.2** Sem IA, eu conseguiria:
*Escala para cada item: Discordo totalmente / Discordo / Não concordo nem discordo / Concordo / Concordo totalmente*
- (a) entender um código que não escrevi
- (b) planejar a solução de um problema
- (c) escrever o código
- (d) encontrar e corrigir erros

*Escala dos itens 4.3 a 4.5: Discordo totalmente / Discordo / Não concordo nem discordo / Concordo / Concordo totalmente*

**4.3** Quando a ferramenta de IA fica indisponível, eu me sinto travado ou frustrado para continuar a tarefa.

**4.4** Quando a IA termina uma tarefa, consigo explicar o que ela mudou e por quê.

**4.5** Com IA, consigo fazer tarefas de programação que não conseguiria fazer sozinho.

**4.6** Sem ajuda de IA, quais destas atividades você conseguiria fazer hoje? *(marque todas que se aplicam)*
- Projetar a estrutura de classes ou módulos de um programa
- Usar um depurador para encontrar um erro
- Desenvolver um programa ou projeto completo, do início ao fim
- Resolver um problema consultando só a documentação
- Nenhuma dessas

**4.7** *(aberta)* Se você tivesse que parar de usar IA para programar a partir de amanhã, o que aconteceria com seu trabalho ou estudo?

---

## Bloco 5 — Mudança percebida

*Escala dos itens 5.1 a 5.4: Diminuiu muito / Diminuiu um pouco / Não mudou / Aumentou um pouco / Aumentou muito*
*Os itens 5.1 a 5.4 aparecem em ordem aleatória.*

**5.1** Desde que começou a usar IA para programar, sua dependência dessas ferramentas...

**5.2** Desde que começou a usar IA, sua capacidade de programar **sem** ajuda de IA...

**5.3** Desde que começou a usar IA, sua habilidade de, **sem ajuda de IA**:
- (a) entender código que não escreveu
- (b) planejar a solução
- (c) escrever código do zero
- (d) encontrar e corrigir erros

**5.4** Desde que começou a usar IA, o quanto você sente que aprende com os problemas que resolve no dia a dia (por exemplo, por que uma solução funciona, APIs e padrões novos)...

**5.5** *(aberta, sempre por último)* Como seu jeito de programar mudou desde que começou a usar IA? Dê um exemplo concreto.

---

## Bloco 6 — Confiança na ferramenta

*Escala dos itens 6.1 a 6.6 e 6.A: Discordo totalmente / Discordo / Não concordo nem discordo / Concordo / Concordo totalmente*

**6.1** Confio nas respostas da [ferramenta].

**6.2** O que a [ferramenta] produz é tão bom quanto o que uma pessoa muito competente produziria.

**6.3** Sei o que vai acontecer na próxima vez que eu usar a [ferramenta], porque entendo como ela se comporta.

**6.4** Acredito no que a [ferramenta] produz mesmo quando não tenho certeza de que está correto.

**6.A** Para mostrar que está lendo com atenção, marque "Concordo" nesta linha. *(checagem de atenção)*

**6.5** Tenho preferência pessoal por usar a [ferramenta] nas minhas tarefas.

**6.6** De modo geral, confio na [ferramenta].

*Escala dos itens 6.7 e 6.8: Nada confiante / Um pouco confiante / Moderadamente confiante / Muito confiante / Extremamente confiante*

**6.7** Quão confiante você está na sua capacidade de avaliar o código que a IA produz?

**6.8** Quão confiante você está na capacidade da IA de ajudar a completar tarefas de programação?

*Itens opcionais (decidir com o orientador). Escala: Totalmente minha / Mais minha que da IA / Igualmente minha e da IA / Mais da IA que minha / Totalmente da IA*

**6.9** Se o código que fiz com a [ferramenta] tiver erros, a responsabilidade seria...

**6.10** O resultado das minhas tarefas de programação feitas com a [ferramenta] se deve principalmente a contribuições...

---

## Bloco 7 — Perfil complementar

**7.1** Há quantos anos você programa (estudo ou trabalho)?
- Menos de 1 / 1–2 / 3–5 / 6–10 / Mais de 10

**7.2** Se trabalha com software, há quantos anos?
- Não trabalho / Menos de 2 / 2–5 / 6–10 / Mais de 10

**7.3** Como você avalia seu nível em programação?
- Iniciante: resolvo problemas simples, ainda com ajuda frequente
- Intermediário: desenvolvo programas sozinho, com dúvidas pontuais
- Avançado: domino as ferramentas e resolvo problemas complexos
- Especialista: oriento outras pessoas e tomo decisões de arquitetura

**7.4** Há quanto tempo você usa IA para programar?
- Menos de 6 meses / 6–12 meses / 1–2 anos / Mais de 2 anos

**7.5** Qual é a posição da sua empresa ou instituição de ensino sobre o uso de IA para programar?
- Proíbe / Restringe / Não há política ou é neutra / Incentiva / Exige / Não sei

**7.6** *(só para estudantes de graduação)* Há quantos anos você está na graduação, contando o ano atual?
- 1 ano / 2 anos / 3 anos / 4 anos / 5 anos / 6 anos ou mais

---

## Para o orientador

### Origem dos blocos

| Bloco | O que mede | Principais fontes |
|---|---|---|
| 1 | Perfil de uso (só o necessário para direcionar o resto) | Merler et al. (2026); Seo et al. (2026) |
| 2 | Profundidade da delegação: jeito de trabalhar, modo de uso, etapas delegadas, controle do agente, motivos para não delegar e pressão para usar | Seo et al. (2026); Alakmeh et al. (2026); Chen et al. (2026); Tang et al. (2026); Ulloa et al. (2026); Jeong et al. (2026) |
| 3 | Delegação por tipo de tarefa (10 tarefas) | Merler et al. (2026); Ferino et al. (2026); Tang et al. (2026), conferido com Watanabe et al. (2026) |
| 4 | Autonomia percebida sem IA | Lee et al. (2025), via Feng et al. (2026); Alakmeh et al. (2026); Chen et al. (2026); Ramalingam e Wiedenbeck (1998), via Dao (2026) |
| 5 | Mudança percebida | Sergeyuk et al. (2026), formato conferido no questionário original; Mehra et al. (2026) |
| 6 | Confiança na ferramenta e na própria avaliação | Amoozadeh et al. (2024), conferido no original, adaptado de Körber (2018); Lee et al. (2025); Seo et al. (2026) |
| 7 | Perfil complementar, incluindo anos na graduação (7.6) para a análise por nível | Merler et al. (2026); Feng et al. (2026); Ferino et al. (2026); Seo et al. (2026), pré-questionário Q4; Tahri Sqalli (2025); Prather et al. (2024) |

### Decisões que dependem do orientador

1. **CEP:** o estudo precisa ser submetido ao Comitê de Ética (Plataforma Brasil) ou se enquadra em dispensa? Isso define o texto do TCLE (0.1).
2. **Tamanho:** sem cortes até o piloto (cerca de 15 minutos). Candidatos a corte se o piloto mostrar fadiga: 4.5, 6.8 (sobrepõe-se em parte aos itens 6.1–6.6) e os opcionais 6.9 e 6.10.
3. **Itens opcionais 6.9 e 6.10** (atribuição de responsabilidade): manter ou retirar?
4. **Autoeficácia (4.6):** item em múltipla escolha, inspirado na versão curta da escala de Ramalingam e Wiedenbeck (1998), citada via Dao (2026), porque o artigo original não foi obtido. A múltipla escolha encurta o questionário, mas não gradua a confiança nem permite calcular a consistência interna. Alternativa aberta: subescala de autoeficácia do MSLQ (Pintrich et al.).
5. **Traduções:** os itens adaptados do inglês (blocos 4 a 6) têm tradução própria, ainda não validada. Propõe-se revisão por duas pessoas e o teste piloto; tradução e retrotradução, se o orientador julgar necessário.
6. **Ferramenta de coleta:** precisa permitir ramificação (2.7 e 7.6), substituição da [ferramenta] pela resposta do 1.3 e ordem aleatória só nos itens 5.1 a 5.4.
7. **Recrutamento e amostra:** forma de recrutamento (turmas, comunidades, bola de neve) e tamanho mínimo por grupo.

### Próximo passo

Piloto com 5 a 10 pessoas (estudantes e profissionais), para avaliar clareza, tempo de resposta e sinais de fadiga: em que bloco as pessoas abandonam e se passam a responder tudo igual nos últimos blocos.
