# Prisma API (backend)

API REST da pesquisa, feita com FastAPI + SQLAlchemy + PostgreSQL.

## Como rodar

Pré-requisitos: Python 3.12+ e Docker Desktop aberto.

```powershell
cd backend

# 1. Ambiente virtual e dependências (só na primeira vez)
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt

# 2. Variáveis de ambiente (só na primeira vez): copie e preencha
copy .env.example .env

# 3. Banco PostgreSQL em contêiner
docker compose up -d

# 4. Cria/atualiza as tabelas (migrações em migrations/versions)
.\.venv\Scripts\alembic upgrade head

# 5. Carga dos módulos e perguntas (pode rodar de novo: só cria o que falta)
.\.venv\Scripts\python -m app.seed

# 6. API em modo desenvolvimento (recarrega ao salvar)
.\.venv\Scripts\fastapi dev app/main.py
```

- API: http://localhost:8000
- Documentação interativa (Swagger): http://localhost:8000/docs
- E-mails enviados pela API (Mailpit): http://localhost:8025

## E-mail (recuperação de senha)

- **Desenvolvimento:** o `docker compose up -d` também sobe o **Mailpit**, um servidor de e-mail
  falso. A API envia para ele por padrão (nenhuma configuração no `.env`), nada é entregue de
  verdade e as mensagens aparecem em http://localhost:8025.
- **Produção:** a API envia pela API HTTP do **Brevo** quando `BREVO_API_KEY` está definida,
  junto com `EMAIL_REMETENTE` (um remetente validado no Brevo) e `FRONTEND_URL` (endereço público
  do site). É por HTTP porque o Railway bloqueia SMTP nos planos mais baratos. Outro servidor SMTP
  também funciona, pelas variáveis `SMTP_*` (modelo em `.env.example`).
- **Hospedagem:** o passo a passo do Railway está em [DEPLOY.md](../DEPLOY.md).

Como funciona: o link leva um token assinado, válido por `RESET_TOKEN_EXPIRE_MINUTES` (30) e de
uso único, porque embute uma impressão da senha atual (trocou a senha, todos os links antigos param
de valer, sem tabela no banco). Ao trocar a senha, `usuarios.senha_alterada_em` derruba os logins
abertos. O pedido é feito pelo CPF (a pessoa pode não lembrar o e-mail): a resposta mostra o
e-mail mascarado (`lu*****@exemplo.com`) ou diz que o CPF não tem conta. Há limite de 3 e-mails por
conta e 10 pedidos por IP a cada 15 minutos; o limite por IP é o que impede testar CPFs em massa
(em memória: vale para um único processo da API).

As tabelas são versionadas com Alembic: a API não cria tabelas sozinha.

## Versionamento das tabelas (Alembic)

- Migrações ficam em `migrations/versions/`, comentadas. A primeira (`0001_estrutura_inicial.py`)
  cria o banco do zero.
- Mudou `app/models.py`? Gere a migração, **revise o arquivo** e aplique:
  ```powershell
  .\.venv\Scripts\alembic revision --autogenerate -m "descricao"
  .\.venv\Scripts\alembic upgrade head
  ```
- `alembic upgrade head --sql` mostra o SQL sem executar (útil para anexar ao TCC).
- O teste `tests/test_migracoes.py` falha se `models.py` e as migrações divergirem.

### Trocar o banco do protótipo pelo novo (uma vez só)

O banco antigo tem tabelas do protótipo (`alternativas`, `nota`) que a migração 0001 não conhece.
Com o Docker Desktop aberto, recrie o volume. **Isso apaga todos os dados, inclusive usuários de teste:**

```powershell
docker compose down -v
docker compose up -d
.\.venv\Scripts\alembic upgrade head
.\.venv\Scripts\python -m app.seed
```

## Testes

```powershell
.\.venv\Scripts\python -m pytest
```

Os testes usam SQLite em memória, então não precisam do PostgreSQL rodando.

## Endpoints

| Método | Rota                 | Descrição                                   | Autenticação |
|--------|----------------------|---------------------------------------------|--------------|
| GET    | `/api/health`        | Verifica se a API está no ar                | —            |
| POST   | `/api/auth/cadastro` | Cria usuário (`nome`, `cpf`, `email`, `senha`) | —         |
| POST   | `/api/auth/login`    | Login com `cpf` e `senha`; devolve o token  | —            |
| POST   | `/api/auth/recuperar-senha` | Recebe o CPF, envia o link ao e-mail da conta e devolve o e-mail mascarado (404 se o CPF não tem conta) | —  |
| POST   | `/api/auth/redefinir-senha` | Troca a senha com o token do link e derruba os logins abertos | — |
| GET    | `/api/usuarios/me`   | Dados do usuário logado                     | Bearer token |
| GET    | `/api/questionario`  | Módulos, escalas e perguntas ativas (sem a resposta da checagem de atenção) | Bearer token |
| GET    | `/api/questionario/participacao` | Situação (`nao_iniciada`, `em_andamento`, `encerrada`) e ordem sorteada do bloco 5 | Bearer token |
| POST   | `/api/questionario/iniciar` | Marca o início e sorteia a ordem dos itens 5.1–5.4 | Bearer token |
| GET    | `/api/questionario/respostas` | Respostas já salvas (para retomar de onde parou) | Bearer token |
| PUT    | `/api/questionario/respostas` | Salva as respostas de algumas perguntas (ex.: um bloco); reenviar substitui. Opção que encerra (TCLE, filtro) devolve `inelegivel` e desvincula | Bearer token |
| POST   | `/api/questionario/concluir` | Confere as obrigatórias, registra a checagem de atenção, devolve `concluida` e desvincula | Bearer token |

## Questionário

As perguntas ficam em `app/questionario_v3.py` (transcrição de `trabalho escrito/questionario_v3.md`)
e são gravadas no banco por `app/seed.py`. Estrutura:

- `modulos`: blocos 0 a 7;
- `escalas` + `opcoes`: escalas reutilizadas (concordância, frequência...); uma opção pertence a
  uma escala **ou** a uma pergunta;
- `perguntas`: `codigo` igual ao do documento (`2.5`, `6.A`), `tipo` (`unica`, `multipla`,
  `matriz`, `aberta`), `condicao` (2.5 ← 1.2, 7.6 ← 1.1), `opcoes_de` (1.3 ← 1.2), `grupo_aleatorio` (5.1–5.3),
  `valor_esperado` (checagem de atenção);
- `subitens`: linhas das matrizes, com o código da variável (`2.5a`, `3.1`).

Respostas em formato longo, uma linha por valor: `respostas(participacao_id, pergunta_id,
subitem_id, opcao_id, valor, texto)`. Múltipla escolha gera uma linha por opção marcada; matriz,
uma por subitem; `valor` é a cópia do número da opção (`NULL` em "Não sei", "Não faço essa tarefa").
`participacoes` guarda status, tempo, `atencao_ok` e a ordem sorteada.

### Trocar a versão do questionário

A carga normal (`app.seed`, também rodada a cada deploy) só acrescenta perguntas novas. Se o banco
tiver outra versão (um código que saiu ou com outro enunciado), ela para com `VersaoDiferente` em
vez de misturar as duas. Para trocar de versão, use o recarregamento, que **apaga as participações e
respostas** (elas apontam para as perguntas antigas) e libera as contas para responder de novo:

```powershell
.\.venv\Scripts\python -m app.recarregar_questionario             # só mostra o que faria
.\.venv\Scripts\python -m app.recarregar_questionario --confirmar  # apaga e recarrega
```

No Railway, sem acesso externo ao banco, a troca é feita no próprio deploy com a variável
`RECARREGAR_QUESTIONARIO=v3` (veja o [DEPLOY.md](../DEPLOY.md)). Só serve antes da coleta. Depois que ela começar, mudanças nas perguntas precisam de outro caminho
(por exemplo, desativar com `ativa=False` e acrescentar com códigos novos).

### Anonimato

`participacoes.usuario_id` só fica preenchido enquanto a pessoa responde. Ao concluir (ou ser
encerrada no TCLE/filtro), a API marca `usuarios.respondeu = true` e apaga `usuario_id` na mesma
transação; depois disso não há como saber de quem é cada participação. Para não reabrir esse
caminho por cruzamento de horários, `usuarios` guarda só a data do cadastro e nenhuma data de
participação. Não acrescente em `usuarios` nada que permita refazer o vínculo.

Depois que houver respostas, não edite nem apague perguntas: desative (`ativa = false`),
senão as respostas antigas passam a apontar para um conteúdo diferente.

