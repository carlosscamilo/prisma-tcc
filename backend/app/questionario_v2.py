"""Questionário v2 (trabalho escrito/questionario_v2.md) em forma de dados, para a carga no banco.

Muda em relação à v1: novo item 7.6 (anos na graduação), só para estudantes de graduação.

Tipos de pergunta:
- "unica":    escolhe uma opção (da própria pergunta ou de uma escala compartilhada);
- "multipla": marca uma ou mais opções;
- "matriz":   vários subitens respondidos com a mesma escala (ex.: 2.4 a–e, bloco 3);
- "aberta":   texto livre.

Opções: string simples, ou dict com
- "valor":         número usado na análise (padrão: 1, 2, 3... na ordem); None = fora da escala
                   (ex.: "Não faço essa tarefa", "Não sei");
- "codigo":        nome estável, usado em condições (ex.: "ide_agente");
- "rotulo_curto":  como a opção aparece no lugar de [ferramenta] (só no 1.2);
- "permite_texto": a opção pede um texto ("Outra: ____");
- "exclusiva":     não pode ser marcada junto com outras ("Nenhuma dessas");
- "encerra":       escolher essa opção encerra a participação (filtro e TCLE).

Campos especiais de pergunta:
- "opcoes_de":       as opções são as que a pessoa marcou em outra pergunta (1.3 ← 1.2);
- "condicao":        só aparece se a condição for atendida (2.7 ← 1.2; 7.6 ← 1.1);
- "grupo_aleatorio": perguntas do mesmo grupo aparecem em ordem sorteada por participante (5.1–5.4);
- "valor_esperado":  checagem de atenção (6.A); nunca é enviado ao frontend;
- "obrigatoria":     padrão True (todas são obrigatórias, inclusive as abertas).

O texto [ferramenta] nos enunciados é trocado pelo frontend pela ferramenta escolhida no 1.3.
"""

# Termo de Consentimento Livre e Esclarecido (0.1). Versão para revisão do orientador:
# a cópia legível, com as pendências, está em trabalho escrito/tcle_v1.md (manter as duas iguais).
# Formato: parágrafos separados por linha em branco; "## " no começo da linha vira subtítulo.
# Os trechos entre colchetes ainda precisam ser preenchidos.
CODIGO_TERMO = "0.1"

TERMO = """
Você está sendo convidado(a) a participar da pesquisa "Delegação a agentes de programação e autonomia percebida para programar sem IA: um estudo com estudantes e profissionais", realizada por Carlos Henrique Camilo Ramos como Trabalho de Conclusão de Curso em Ciência da Computação na Faculdade Nova Roma (Recife), sob orientação do Prof. MSc. Henning Summer.

Leia este termo com atenção. Se tiver qualquer dúvida, fale com o pesquisador pelos contatos no fim do texto antes de decidir.

## Objetivo da pesquisa
Ferramentas de inteligência artificial (IA) passaram a escrever, corrigir e explicar código. Esta pesquisa quer entender como estudantes e profissionais dividem o trabalho de programação com essas ferramentas e como avaliam a própria capacidade de programar sem elas.

## Quem pode participar
Estudantes de cursos de computação e profissionais de software, com 18 anos ou mais, que já usaram alguma ferramenta de IA para escrever ou alterar código.

## Como é a participação
Você vai responder a um questionário online, uma única vez. São perguntas de múltipla escolha sobre como você usa IA para programar, o que delega a ela, como se sente programando sem IA, o que mudou desde que começou a usar e quanto confia na ferramenta, além de algumas perguntas sobre sua experiência. Há também duas perguntas abertas, em que você responde com suas palavras. O preenchimento leva cerca de 15 minutos. Não existem respostas certas ou erradas: o que interessa é a sua experiência real.

Enquanto você responde, as respostas ficam guardadas apenas neste navegador. Elas só são enviadas quando você clica em "Finalizar".

## Seus dados e o anonimato
Para acessar o questionário, você criou uma conta com nome, CPF e e-mail. Esses dados são usados apenas para impedir que a mesma pessoa responda mais de uma vez, para recuperar a senha e para enviar o resultado da pesquisa. Eles nunca entram na análise.

Suas respostas são gravadas separadas da sua conta. Ao finalizar, o sistema apaga a ligação entre a conta e as respostas e guarda apenas a informação de que você já participou. A partir desse momento, nem o pesquisador consegue saber quais respostas são suas.

Os resultados serão apresentados somente de forma agregada, como porcentagens e médias. Trechos das respostas abertas podem ser citados no trabalho sem nada que identifique quem os escreveu; por isso, evite escrever nelas seu nome, o nome da sua empresa ou de colegas.

Somente o pesquisador e o orientador têm acesso aos dados, que são tratados conforme a Lei Geral de Proteção de Dados (Lei nº 13.709/2018). As respostas anônimas poderão ser guardadas por tempo indeterminado; como não identificam ninguém, isso não expõe você. Os dados da conta serão apagados [prazo a confirmar, ex.: depois do envio do resultado da pesquisa].

## Riscos e benefícios
Os riscos são mínimos: cansaço ao responder e algum desconforto ao refletir sobre o seu uso de IA ou sobre a sua capacidade de programar sem ela. Existe ainda o risco, comum a qualquer sistema online, de acesso indevido aos dados da conta; para reduzi-lo, a senha é guardada de forma criptografada e as respostas ficam separadas da conta.

Você não terá benefício direto, mas vai contribuir para entender como a IA está mudando a forma de programar e de aprender a programar. O resultado final da pesquisa será enviado ao e-mail da sua conta.

## Participação voluntária
A participação é voluntária e não envolve pagamento nem custo para você. Você pode se recusar a participar ou desistir a qualquer momento antes de finalizar, sem nenhum prejuízo, inclusive na sua relação com professores ou com a instituição. Se desistir antes de finalizar, nenhuma resposta sua é enviada.

Depois de finalizar, não é possível retirar as respostas, porque elas não podem mais ser associadas a você.

## Contato
Pesquisador: Carlos Henrique Camilo Ramos, carlos_camilo250@hotmail.com.
Orientador: Prof. MSc. Henning Summer, henning.summer@faculdadenovaroma.com.br.
[Se houver aprovação do Comitê de Ética em Pesquisa: nome do CEP, número do parecer (CAAE), endereço, telefone e e-mail.]

Você pode baixar uma cópia deste termo pelo ícone de download, no topo desta janela, ou pedi-la a qualquer momento pelo e-mail do pesquisador.

## Declaração
Ao marcar a caixa "Li e estou de acordo com o Termo de Uso e Política de Privacidade" e seguir para as perguntas, você declara que tem 18 anos ou mais, que leu e entendeu este termo, que teve a oportunidade de tirar suas dúvidas e que aceita participar voluntariamente da pesquisa.
""".strip()

ESCALAS = {
    "concordancia": [
        "Discordo totalmente",
        "Discordo",
        "Não concordo nem discordo",
        "Concordo",
        "Concordo totalmente",
    ],
    "frequencia": ["Nunca", "Raramente", "Às vezes", "Frequentemente", "Sempre"],
    "confianca": [
        "Nada confiante",
        "Um pouco confiante",
        "Moderadamente confiante",
        "Muito confiante",
        "Extremamente confiante",
    ],
    "mudanca": [
        "Diminuiu muito",
        "Diminuiu um pouco",
        "Não mudou",
        "Aumentou um pouco",
        "Aumentou muito",
    ],
    "quem_faz": ["Só eu", "Mais eu que a IA", "Dividido", "Mais a IA que eu", "Só a IA"],
    "delegacao_tarefa": [
        {"rotulo": "Não faço essa tarefa", "valor": None, "codigo": "nao_faco"},
        "Faço sem IA",
        "A IA ajuda, eu escrevo",
        "Divido com a IA",
        "A IA faz, eu reviso",
        "A IA faz, eu não reviso",
    ],
    "atribuicao": [
        "Totalmente minha",
        "Mais minha que da IA",
        "Igualmente minha e da IA",
        "Mais da IA que minha",
        "Totalmente da IA",
    ],
}

MODULOS = [
    (0, "Elegibilidade e consentimento", "Termo de consentimento e confirmação de que você pode participar."),
    (1, "Perfil de uso", "Quais ferramentas de IA você usa para programar e com que frequência."),
    (2, "Profundidade da delegação", "Como você divide o trabalho de programação com a IA."),
    (3, "Delegação por tipo de tarefa", "Quanto você delega à IA em cada tipo de tarefa."),
    (4, "Autonomia sem IA", "O que você consegue fazer quando programa sem IA."),
    (5, "Mudança percebida", "O que mudou desde que você começou a usar IA para programar."),
    (6, "Confiança na ferramenta", "Sua confiança na ferramenta de IA que você mais usa."),
    (7, "Perfil complementar", "Experiência em programação e contexto de trabalho ou estudo."),
]

PERGUNTAS = [
    # ---------- Bloco 0 ----------
    {
        "codigo": CODIGO_TERMO,
        "modulo": 0,
        "tipo": "unica",
        "enunciado": "Termo de Consentimento Livre e Esclarecido",
        "instrucao": TERMO,  # aparece num diálogo antes das perguntas
        "opcoes": [
            {"rotulo": "Li e concordo em participar", "codigo": "concordo"},
            {"rotulo": "Não concordo", "codigo": "nao_concordo", "encerra": True},
        ],
    },
    {
        "codigo": "0.2",
        "modulo": 0,
        "tipo": "unica",
        "enunciado": "Você já usou alguma ferramenta de inteligência artificial para escrever ou alterar código?",
        "opcoes": [
            {"rotulo": "Sim", "codigo": "sim"},
            {"rotulo": "Não", "codigo": "nao", "encerra": True},
        ],
    },
    # ---------- Bloco 1 ----------
    {
        "codigo": "1.1",
        "modulo": 1,
        "tipo": "unica",
        "enunciado": "Você é:",
        "opcoes": [
            {"rotulo": "Estudante de graduação", "codigo": "graduacao"},
            {"rotulo": "Estudante de pós-graduação", "codigo": "pos_graduacao"},
            {"rotulo": "Profissional", "codigo": "profissional"},
            {"rotulo": "Estudante e profissional", "codigo": "estudante_profissional"},
        ],
    },
    {
        "codigo": "1.2",
        "modulo": 1,
        "tipo": "multipla",
        "enunciado": "Quais ferramentas de IA você usa para programar?",
        "instrucao": "Marque todas que se aplicam.",
        "opcoes": [
            {
                "rotulo": "Autocompletar (ex.: sugestões do Copilot enquanto digita)",
                "codigo": "autocompletar",
                "rotulo_curto": "ferramenta de autocompletar",
            },
            {
                "rotulo": "Conversa (ex.: ChatGPT, Claude, Gemini)",
                "codigo": "conversa",
                "rotulo_curto": "ferramenta de conversa",
            },
            {
                "rotulo": "IDE com agente (ex.: Cursor, modo agente do Copilot, Windsurf)",
                "codigo": "ide_agente",
                "rotulo_curto": "IDE com agente",
            },
            {
                "rotulo": "Agente de terminal (ex.: Claude Code, Codex CLI, Gemini CLI)",
                "codigo": "agente_terminal",
                "rotulo_curto": "ferramenta de agente de terminal",
            },
            {"rotulo": "Outra", "codigo": "outra", "permite_texto": True},
        ],
    },
    {
        "codigo": "1.3",
        "modulo": 1,
        "tipo": "unica",
        "enunciado": "Qual delas você mais usa?",
        "instrucao": "Escolha uma das ferramentas que você marcou na pergunta anterior.",
        "opcoes_de": "1.2",
    },
    {
        "codigo": "1.4",
        "modulo": 1,
        "tipo": "unica",
        "enunciado": "Com que frequência você usa IA para programar?",
        "opcoes": [
            "Raramente (menos de uma vez por mês)",
            "Mensalmente",
            "Semanalmente",
            "Diariamente",
            "Em quase toda tarefa",
        ],
    },
    # ---------- Bloco 2 ----------
    {
        "codigo": "2.1",
        "modulo": 2,
        "tipo": "unica",
        "enunciado": "Ao resolver uma tarefa de programação, qual frase descreve melhor seu jeito mais comum de trabalhar?",
        "opcoes": [
            "Trabalho sozinho, sem IA",
            "Começo sozinho e uso IA se travar",
            "Misturo trabalho próprio e IA o tempo todo",
            "Começo pela IA e assumo se precisar",
            "Deixo a IA fazer e só confiro o resultado",
        ],
    },
    {
        "codigo": "2.2",
        "modulo": 2,
        "tipo": "unica",
        "enunciado": "Qual modo de uso da IA você mais usa?",
        "opcoes": [
            "Autocompletar: a IA completa enquanto eu digito",
            "Seleção: escrevo e peço para a IA melhorar trechos",
            "Conversa: descrevo a tarefa e recebo o código pronto",
            "Agente supervisionado: o agente edita arquivos e executa comandos, e eu acompanho e aprovo cada passo",
            "Agente com autonomia: passo a tarefa e as restrições e deixo o agente seguir, revisando só no fim",
        ],
    },
    {
        "codigo": "2.3",
        "modulo": 2,
        "tipo": "unica",
        "enunciado": "Em média, que parte do código gerado pela IA você mantém sem reescrever?",
        "opcoes": [
            {"rotulo": "0%", "valor": 0},
            {"rotulo": "25%", "valor": 25},
            {"rotulo": "50%", "valor": 50},
            {"rotulo": "75%", "valor": 75},
            {"rotulo": "100%", "valor": 100},
        ],
    },
    {
        "codigo": "2.4",
        "modulo": 2,
        "tipo": "matriz",
        "enunciado": "Quando você usa IA numa tarefa de programação, quem costuma fazer cada etapa?",
        "escala": "quem_faz",
        "subitens": [
            ("2.4a", "Entender o código ou o problema"),
            ("2.4b", "Planejar a solução"),
            ("2.4c", "Escrever o código"),
            ("2.4d", "Depurar"),
            ("2.4e", "Verificar se o resultado está correto"),
        ],
    },
    {
        "codigo": "2.5",
        "modulo": 2,
        "tipo": "unica",
        "enunciado": "Com que frequência você pede à IA para resolver antes de tentar entender o problema por conta própria?",
        "escala": "frequencia",
    },
    {
        "codigo": "2.6",
        "modulo": 2,
        "tipo": "unica",
        "enunciado": "Quando a tarefa envolve um código ou uma tecnologia que você não conhece, você delega à IA...",
        "opcoes": ["Bem menos", "Menos", "O mesmo", "Mais", "Bem mais"],
    },
    {
        "codigo": "2.7",
        "modulo": 2,
        "tipo": "matriz",
        "enunciado": "Quando você usa um agente, com que frequência você:",
        "escala": "frequencia",
        "condicao": {"pergunta": "1.2", "alguma_opcao": ["ide_agente", "agente_terminal"]},
        "subitens": [
            ("2.7a", 'define restrições explícitas (ex.: "não altere X", "se der erro, pare e me pergunte")'),
            ("2.7b", "usa arquivos de regras ou de contexto (ex.: AGENTS.md, CLAUDE.md, regras do Cursor)"),
            ("2.7c", "pede um plano antes da implementação"),
            ("2.7d", 'deixa o agente decidir ("você decide")'),
        ],
    },
    {
        "codigo": "2.8",
        "modulo": 2,
        "tipo": "matriz",
        "enunciado": "Com que frequência você deixa de usar IA numa tarefa porque:",
        "escala": "frequencia",
        "subitens": [
            ("2.8a", "essa tarefa faz parte do que considero meu trabalho ou meu ofício"),
            ("2.8b", "sou eu quem responde pelo resultado e não teria como verificar o que a IA fez"),
            ("2.8c", "meu time, meus professores ou meus colegas veem mal o uso de IA"),
        ],
    },
    {
        "codigo": "2.9",
        "modulo": 2,
        "tipo": "unica",
        "enunciado": "Com que frequência você usa IA numa tarefa principalmente porque é esperado que você use "
        "(pela empresa, pelo time ou pelos professores)?",
        "escala": "frequencia",
    },
    # ---------- Bloco 3 ----------
    {
        "codigo": "3",
        "modulo": 3,
        "tipo": "matriz",
        "enunciado": "Para cada tarefa, quanto você delega à IA?",
        "escala": "delegacao_tarefa",
        "subitens": [
            ("3.1", "Entender o problema ou os requisitos"),
            ("3.2", "Planejar a solução ou decidir a arquitetura"),
            ("3.3", "Entender código existente do projeto"),
            ("3.4", "Escrever código novo"),
            ("3.5", "Modificar ou refatorar código existente (incluindo ajustar estilo e padrões do projeto)"),
            ("3.6", "Depurar e corrigir erros"),
            ("3.7", "Escrever testes e verificar se o código funciona"),
            ("3.8", "Configurar ambiente e executar comandos (dependências, git, servidor)"),
            ("3.9", "Escrever documentação"),
            ("3.10", "Aprender um conceito ou uma tecnologia nova"),
        ],
    },
    # ---------- Bloco 4 ----------
    {
        "codigo": "4.1",
        "modulo": 4,
        "tipo": "unica",
        "enunciado": "Quão confiante você está na sua capacidade de completar tarefas de programação sem IA?",
        "escala": "confianca",
    },
    {
        "codigo": "4.2",
        "modulo": 4,
        "tipo": "matriz",
        "enunciado": "Sem IA, eu conseguiria:",
        "escala": "concordancia",
        "subitens": [
            ("4.2a", "entender um código que não escrevi"),
            ("4.2b", "planejar a solução de um problema"),
            ("4.2c", "escrever o código"),
            ("4.2d", "encontrar e corrigir erros"),
        ],
    },
    {
        "codigo": "4.3",
        "modulo": 4,
        "tipo": "unica",
        "enunciado": "Quando a ferramenta de IA fica indisponível, eu me sinto travado ou frustrado para continuar a tarefa.",
        "escala": "concordancia",
    },
    {
        "codigo": "4.4",
        "modulo": 4,
        "tipo": "unica",
        "enunciado": "Quando a IA termina uma tarefa, consigo explicar o que ela mudou e por quê.",
        "escala": "concordancia",
    },
    {
        "codigo": "4.5",
        "modulo": 4,
        "tipo": "unica",
        "enunciado": "Com IA, consigo fazer tarefas de programação que não conseguiria fazer sozinho.",
        "escala": "concordancia",
    },
    {
        "codigo": "4.6",
        "modulo": 4,
        "tipo": "multipla",
        "enunciado": "Sem ajuda de IA, quais destas atividades você conseguiria fazer hoje?",
        "instrucao": "Marque todas que se aplicam.",
        "opcoes": [
            {"rotulo": "Projetar a estrutura de classes ou módulos de um programa", "codigo": "projetar"},
            {"rotulo": "Usar um depurador para encontrar um erro", "codigo": "depurador"},
            {"rotulo": "Desenvolver um programa ou projeto completo, do início ao fim", "codigo": "projeto_completo"},
            {"rotulo": "Resolver um problema consultando só a documentação", "codigo": "documentacao"},
            {"rotulo": "Nenhuma dessas", "codigo": "nenhuma", "valor": None, "exclusiva": True},
        ],
    },
    {
        "codigo": "4.7",
        "modulo": 4,
        "tipo": "aberta",
        "enunciado": "Se você tivesse que parar de usar IA para programar a partir de amanhã, "
        "o que aconteceria com seu trabalho ou estudo?",
    },
    # ---------- Bloco 5 ----------
    {
        "codigo": "5.1",
        "modulo": 5,
        "tipo": "unica",
        "grupo_aleatorio": "bloco5",
        "enunciado": "Desde que começou a usar IA para programar, sua dependência dessas ferramentas...",
        "escala": "mudanca",
    },
    {
        "codigo": "5.2",
        "modulo": 5,
        "tipo": "unica",
        "grupo_aleatorio": "bloco5",
        "enunciado": "Desde que começou a usar IA, sua capacidade de programar **sem** ajuda de IA...",
        "escala": "mudanca",
    },
    {
        "codigo": "5.3",
        "modulo": 5,
        "tipo": "matriz",
        "grupo_aleatorio": "bloco5",
        "enunciado": "Desde que começou a usar IA, sua habilidade de, **sem ajuda de IA**:",
        "escala": "mudanca",
        "subitens": [
            ("5.3a", "entender código que não escreveu"),
            ("5.3b", "planejar a solução"),
            ("5.3c", "escrever código do zero"),
            ("5.3d", "encontrar e corrigir erros"),
        ],
    },
    {
        "codigo": "5.4",
        "modulo": 5,
        "tipo": "unica",
        "grupo_aleatorio": "bloco5",
        "enunciado": "Desde que começou a usar IA, o quanto você sente que aprende com os problemas que resolve "
        "no dia a dia (por exemplo, por que uma solução funciona, APIs e padrões novos)...",
        "escala": "mudanca",
    },
    {
        "codigo": "5.5",
        "modulo": 5,
        "tipo": "aberta",
        "enunciado": "Como seu jeito de programar mudou desde que começou a usar IA? Dê um exemplo concreto.",
    },
    # ---------- Bloco 6 ----------
    {
        "codigo": "6.1",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Confio nas respostas da [ferramenta].",
        "escala": "concordancia",
    },
    {
        "codigo": "6.2",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "O que a [ferramenta] produz é tão bom quanto o que uma pessoa muito competente produziria.",
        "escala": "concordancia",
    },
    {
        "codigo": "6.3",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Sei o que vai acontecer na próxima vez que eu usar a [ferramenta], porque entendo como ela se comporta.",
        "escala": "concordancia",
    },
    {
        "codigo": "6.4",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Acredito no que a [ferramenta] produz mesmo quando não tenho certeza de que está correto.",
        "escala": "concordancia",
    },
    {
        "codigo": "6.A",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": 'Para mostrar que está lendo com atenção, marque "Concordo" nesta linha.',
        "escala": "concordancia",
        "valor_esperado": 4,  # "Concordo"
    },
    {
        "codigo": "6.5",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Tenho preferência pessoal por usar a [ferramenta] nas minhas tarefas.",
        "escala": "concordancia",
    },
    {
        "codigo": "6.6",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "De modo geral, confio na [ferramenta].",
        "escala": "concordancia",
    },
    {
        "codigo": "6.7",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Quão confiante você está na sua capacidade de avaliar o código que a IA produz?",
        "escala": "confianca",
    },
    {
        "codigo": "6.8",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Quão confiante você está na capacidade da IA de ajudar a completar tarefas de programação?",
        "escala": "confianca",
    },
    {
        "codigo": "6.9",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "Se o código que fiz com a [ferramenta] tiver erros, a responsabilidade seria...",
        "escala": "atribuicao",
    },
    {
        "codigo": "6.10",
        "modulo": 6,
        "tipo": "unica",
        "enunciado": "O resultado das minhas tarefas de programação feitas com a [ferramenta] se deve "
        "principalmente a contribuições...",
        "escala": "atribuicao",
    },
    # ---------- Bloco 7 ----------
    {
        "codigo": "7.1",
        "modulo": 7,
        "tipo": "unica",
        "enunciado": "Há quantos anos você programa (estudo ou trabalho)?",
        "opcoes": ["Menos de 1", "1–2", "3–5", "6–10", "Mais de 10"],
    },
    {
        "codigo": "7.2",
        "modulo": 7,
        "tipo": "unica",
        "enunciado": "Se trabalha com software, há quantos anos?",
        "opcoes": [
            {"rotulo": "Não trabalho", "valor": 0, "codigo": "nao_trabalho"},
            "Menos de 2",
            "2–5",
            "6–10",
            "Mais de 10",
        ],
    },
    {
        "codigo": "7.3",
        "modulo": 7,
        "tipo": "unica",
        "enunciado": "Como você avalia seu nível em programação?",
        "opcoes": [
            "Iniciante: resolvo problemas simples, ainda com ajuda frequente",
            "Intermediário: desenvolvo programas sozinho, com dúvidas pontuais",
            "Avançado: domino as ferramentas e resolvo problemas complexos",
            "Especialista: oriento outras pessoas e tomo decisões de arquitetura",
        ],
    },
    {
        "codigo": "7.4",
        "modulo": 7,
        "tipo": "unica",
        "enunciado": "Há quanto tempo você usa IA para programar?",
        "opcoes": ["Menos de 6 meses", "6–12 meses", "1–2 anos", "Mais de 2 anos"],
    },
    {
        "codigo": "7.5",
        "modulo": 7,
        "tipo": "unica",
        "enunciado": "Qual é a posição da sua empresa ou instituição de ensino sobre o uso de IA para programar?",
        "opcoes": [
            "Proíbe",
            "Restringe",
            "Não há política ou é neutra",
            "Incentiva",
            "Exige",
            {"rotulo": "Não sei", "valor": None, "codigo": "nao_sei"},
        ],
    },
    {
        "codigo": "7.6",
        "modulo": 7,
        "tipo": "unica",
        "enunciado": "Há quantos anos você está na graduação, contando o ano atual?",
        "opcoes": ["1 ano", "2 anos", "3 anos", "4 anos", "5 anos", "6 anos ou mais"],
        "condicao": {"pergunta": "1.1", "alguma_opcao": ["graduacao", "estudante_profissional"]},
    },
]
