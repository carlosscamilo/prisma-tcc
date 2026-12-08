# Revisão da codificação da 5.4

Apoio para decidir a codificação das respostas abertas ao item 5.4 ("como mudou seu jeito de programar desde que começou a usar IA, com um exemplo concreto"). A proposta está em `analise/saida/respostas_abertas_5_4_proposta.csv`. Depois das decisões, a versão final vai para as colunas `codigos` e `tema` de `respostas_abertas_5_4.csv`, e o texto de `resultados.tex` (seção "Respostas abertas") é reescrito com as contagens.

## Como usar

1. Ler a tabela da proposta (seção 1) e marcar as discordâncias.
2. Decidir os pontos da seção 2, um por um. Cada ponto tem uma recomendação, mas a decisão é sua.
3. Preencher o quadro de decisões (seção 3) e me passar.

## 1. Proposta atual

Uma resposta pode ter mais de um tema; por isso as contagens somam mais que 17.

| Tema | n | Participantes |
|---|---|---|
| T1. Velocidade e praticidade | 6 | P12, P15, P17, P19, P21, P22 |
| T2. Do escrever ao especificar e revisar | 5 | P12, P16, P17, P21, P24 |
| T7. Ampliação do uso (novo) | 5 | P10, P13, P23, P26, P27 |
| T3. Responsabilidade e verificação | 3 | P12, P21, P24 |
| T5. Pressão para usar | 3 | P16, P20, P23 |
| T4. Dependência | 2 | P14, P18 |
| T6. Apoio ao aprendizado | 2 | P11, P15 |

| P | Resumo da resposta | Temas propostos |
|---|---|---|
| 10 | Passou de tirar dúvidas a usar "quase como um pair programming" | T7 |
| 11 | Mais confiança nas próprias decisões; IA "como ajuda ao invés de um escoro"; aprende mais rápido | T6 |
| 12 | Escreve especificação; IA gera a primeira versão; revisa, testa, corrige; "a responsabilidade de entender e validar [...] continua sendo minha" | T2, T3, T1 |
| 13 | Usa IA do começo ao fim do projeto | T7 |
| 14 | "Criou uma dependência" | T4 |
| 15 | Depuração mais ágil; a IA explicou o porquê e ele aprendeu o conceito | T1, T6 |
| 16 | "Preciso usar a IA para tudo no trabalho"; "mais reviso [...] do que programo" | T2, T5 |
| 17 | Arquitetura importa mais que codar; "autonomia que a IA me traz" | T2, T1 |
| 18 | "Não programo mais" | T4 |
| 19 | Tarefa de semanas feita em 1 dia | T1 |
| 20 | Forma antiga obsoleta; empresas sugerem IA em 100%; "ou você se adequa, ou ficará para trás" | T5 |
| 21 | Menos pesquisa; IA faz o operacional; entende, decide e revisa; "não subo código que eu não entenda" | T1, T2, T3 |
| 22 | Acha respostas mais rápido do que em documentação e fóruns | T1 |
| 23 | "Impossível não usar [...] por conta de prazos"; delega e supervisiona do planejamento aos testes | T5, T7 |
| 24 | Parou de se importar com os detalhes; entende só a lógica; revisa e refina várias vezes | T2, T3 |
| 26 | "Agora não tem mais limite" | T7 |
| 27 | Passou a usar IA para refatorar, melhorar desempenho e gerar testes | T7 |

## 2. Pontos para decidir

### 2.1 Incluir o tema "Ampliação do uso"?

Respostas que descrevem a IA entrando em mais etapas ou tarefas (P10, P13, P23, P26, P27). Hoje o texto tem cinco temas e não tem este.

- **Prós:** 5 respostas, empatado como 2º tema mais frequente; deixar de fora esconderia quase um terço da amostra. Conversa direto com o bloco 2 (profundidade da delegação) e o bloco 3 (tipos de tarefa): é o relato da delegação ficando mais profunda e mais ampla.
- **Contras:** é mais uma descrição do uso do que uma percepção sobre a própria habilidade, que é o foco da pergunta de pesquisa. As respostas são curtas (P13, P26, P27 têm uma linha), o que dá pouca profundidade ao tema.
- **Alternativa:** fundir com T2 num tema "Mudança no papel e no alcance do uso". Fica mais enxuto, mas mistura "faço outras coisas" (T2) com "uso em mais coisas" (T7).
- **Recomendação:** incluir como tema próprio. É o achado que mais conversa com os blocos quantitativos.

### 2.2 P18: "Não programo mais"

- **Opção A, dependência (T4), como está:** leitura de perda: a pessoa deixou de programar.
- **Opção B, mudança de papel (T2):** leitura neutra: a pessoa só especifica e revisa, como P16.
- **Opção C, não codificar:** resposta curta demais para interpretar.
- **Prós de A:** o tom é de perda e casa com P14; mantém o tema Dependência com 2 respostas.
- **Contras de A:** é uma inferência; a resposta não diz que ela não *conseguiria* programar.
- **Sugestão para decidir:** ver as respostas fechadas do P18 em `dados_limpos.csv` (2.1, 2.2, 4.1, 5.1). Se ele relata dependência aumentada (5.1) e pouca confiança sem IA (4.1), A se sustenta; se não, B. Posso fazer essa consulta.
- **Recomendação:** A, se as respostas fechadas confirmarem; senão, C, registrando a ambiguidade.

### 2.3 P26: "Agora não tem mais limite"

- **Opção A, ampliação do uso (T7), como está:** a IA ampliou o que a pessoa consegue fazer.
- **Opção B, não codificar:** só "não tem mais limite" não diz a respeito de quê.
- **Prós de A:** é a leitura mais provável e lembra o achado do #118 (com o agente, fazer o que não faria sozinho).
- **Contras de A:** pode ser lido como capacidade percebida (autonomia) ou como volume de uso; a codificação seria um palpite.
- **Recomendação:** B, deixar como "não codificável" e dizer no texto quantas respostas ficaram de fora. Isso deixa T7 com 4.

### 2.4 P16: pressão ou dependência?

"Hoje eu preciso usar a IA para tudo no trabalho, então eu mais reviso o que a IA faz do que programo de fato."

- **Opção A, pressão (T5), como está:** "preciso" lido como exigência do trabalho ("no trabalho").
- **Opção B, dependência (T4):** "preciso" lido como não conseguir trabalhar sem.
- **Prós de A:** "no trabalho" aponta para o contexto externo; casa com P20 e P23.
- **Contras de A:** a frase não fala em empresa, prazo ou exigência.
- **Sugestão para decidir:** ver o 2.7 (pressão para usar) e o 7.5 (política da organização) do P16. Se ele relata pressão ou política que exige, A.
- **Recomendação:** A, conferindo o 2.7 e o 7.5.

### 2.5 P24 em "Responsabilidade e verificação"?

P24 diz que revisa e refina várias vezes, mas também que "parei de me importar" com os detalhes e entende "somente a lógica".

- **Manter em T3:** ele descreve verificação ativa.
- **Tirar de T3:** o tema, como está escrito no texto, é "manter para si o entendimento"; P24 diz o contrário, abre mão do entendimento detalhado.
- **Recomendação:** manter em T2 e tirar de T3. No texto, P24 pode aparecer como contraponto: revisa muito, mas não busca entender tudo. T3 fica com 2 (P12, P21).

### 2.6 Temas com 2 respostas (Dependência e Apoio ao aprendizado)

- **Opção A, manter como temas:** são os dois mais ligados à pergunta de pesquisa (autonomia sem IA e aprendizagem).
- **Opção B, juntar num parágrafo "em menor número":** como o texto já faz com o aprendizado.
- **Prós de A:** dá visibilidade a relatos que vão em direções opostas (perda × ganho), o que é um achado em si.
- **Contras de A:** tema com 2 respostas é fraco; um avaliador pode questionar.
- **Recomendação:** B para os dois, mas no mesmo parágrafo, mostrando o contraste: alguns relatam perda (P14, P18), outros dizem aprender mais (P11, P15).

### 2.7 P11 e P17 falam em autonomia e confiança

P11 ("mais confiança em minhas decisões") e P17 ("a autonomia que a IA me traz") usam o vocabulário do construto central, mas no sentido de autonomia *com* IA, não *sem* IA.

- **Prós de destacar no texto:** mostra que os participantes entendem "autonomia" de outro jeito que o questionário; vale para a discussão e para a limitação do bloco 4.
- **Contras:** são só duas respostas.
- **Recomendação:** não criar tema; citar os dois trechos na discussão (pendência 4).

### 2.8 Como relatar as contagens

- **Opção A:** número de respostas por tema, avisando que uma resposta pode ter mais de um tema.
- **Opção B:** só os temas, sem contagem (comum em análise temática qualitativa).
- **Prós de A:** a própria pendência no texto pede contagens; com 17 respostas, os números ajudam a ler o peso de cada tema.
- **Contras de A:** contagem pode sugerir representatividade que a amostra não tem.
- **Recomendação:** A, numa tabela curta, com a ressalva.

### 2.9 Codificação por uma pessoa só

Braun e Clarke (2006) aceitam um codificador, mas um avaliador pode perguntar sobre confiabilidade.

- **Opção A:** você revisa a proposta (que eu fiz) e decide; na metodologia, descrever assim: codificação inicial com apoio de IA, revisada e decidida pelo autor. É coerente com o que já foi feito na triagem.
- **Opção B:** pedir a uma segunda pessoa (orientador ou colega) que codifique e comparar.
- **Prós de B:** mais robusto. **Contras de B:** mais tempo, e com 17 respostas o ganho é pequeno.
- **Recomendação:** A, registrando nas limitações.

## 3. Quadro de decisões

| Ponto | Decisão |
|---|---|
| 2.1 Tema "Ampliação do uso" | |
| 2.2 P18 | |
| 2.3 P26 | |
| 2.4 P16 | |
| 2.5 P24 em T3 | |
| 2.6 Temas com 2 respostas | |
| 2.7 P11 e P17 na discussão | |
| 2.8 Contagens | |
| 2.9 Codificador | |
| Outras discordâncias da tabela da seção 1 | |

Com todas as recomendações aceitas, as contagens ficam: T1 6, T2 5, T7 4, T5 3, T3 2, T4 2, T6 2, e 1 resposta não codificada (P26).
