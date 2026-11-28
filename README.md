# Prisma

Sistema web da pesquisa **"Delegação a agentes de programação e autonomia percebida para programar sem IA: um estudo com estudantes e profissionais"**, Trabalho de Conclusão de Curso em Ciência da Computação na Faculdade Nova Roma (Recife).

- **Autor:** Carlos Henrique Camilo Ramos
- **Orientador:** Prof. MSc. Henning Summer

A pesquisa quer entender como estudantes e profissionais dividem o trabalho de programação com ferramentas de IA e como avaliam a própria capacidade de programar sem elas. O Prisma aplica o questionário da pesquisa e guarda as respostas de forma anônima.

## O que o sistema faz

- **Conta por CPF:** cadastro, login com "Lembrar-me" e recuperação de senha por e-mail. O CPF impede que a mesma pessoa responda duas vezes.
- **Termo de consentimento (TCLE):** aparece num diálogo antes das perguntas. O aceite só é liberado depois de rolar o termo até o fim, e dá para baixar uma cópia.
- **Questionário:** 8 módulos (0 a 7). Há perguntas condicionais, itens em ordem sorteada, uma checagem de atenção e um filtro de elegibilidade que encerra a participação.
- **Rascunho no navegador:** as respostas ficam salvas localmente enquanto a pessoa responde. Elas só vão para o servidor ao clicar em "Finalizar".
- **Anonimização:** ao finalizar, a ligação entre a conta e as respostas é apagada. Depois disso, nem o pesquisador consegue saber de quem são as respostas.
- **Uma participação por conta:** quem já respondeu vê a tela de agradecimento e não pode responder de novo.

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| [`backend/`](backend/) | API REST em FastAPI + SQLAlchemy + PostgreSQL, com migrações Alembic e testes em pytest. O [README do backend](backend/README.md) detalha os endpoints, o modelo de dados e o anonimato. |
| [`frontend/`](frontend/) | Site em React 19 + Vite + Tailwind CSS 4. |
| [`trabalho escrito/`](trabalho%20escrito/) | Texto do TCC (LaTeX), questionário, TCLE, política de privacidade e materiais da revisão de literatura. |

Documentos da pesquisa:

- [Questionário v1](trabalho%20escrito/questionario_v1.md)
- [Termo de Consentimento Livre e Esclarecido](trabalho%20escrito/tcle_v1.md)
- [Política de Privacidade](trabalho%20escrito/politica_privacidade_v1.md)

Os PDFs dos artigos citados não estão no repositório, por direitos autorais.

## Como rodar localmente

Pré-requisitos: Python 3.12+, Node.js 20+ e Docker Desktop aberto. Os comandos abaixo são para PowerShell, no Windows.

### 1. Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env               # preencha SECRET_KEY e a senha do banco
docker compose up -d                 # PostgreSQL + Mailpit (e-mails de teste)
.\.venv\Scripts\alembic upgrade head # cria as tabelas
.\.venv\Scripts\python -m app.seed   # carrega módulos e perguntas
.\.venv\Scripts\fastapi dev app/main.py
```

- API: http://localhost:8000
- Documentação interativa: http://localhost:8000/docs
- E-mails enviados em desenvolvimento: http://localhost:8025

### 2. Frontend

Em outro terminal:

```powershell
cd frontend
npm install
npm run dev
```

O site abre em http://localhost:5173. Se a API estiver em outro endereço, copie `frontend/.env.example` para `frontend/.env.local` e ajuste `VITE_API_URL`.

### Testes e verificação

```powershell
cd backend;  .\.venv\Scripts\python -m pytest   # usa SQLite em memória, não precisa do Docker
cd frontend; npm run lint; npm run build
```

## Hospedagem

O site é preparado para o Railway (API, site e PostgreSQL), com e-mails pelo Brevo. O passo a passo está em [DEPLOY.md](DEPLOY.md).

## Privacidade

- **Senhas:** guardadas com hash Argon2.
- **Data do cadastro:** o banco não guarda horários que permitam cruzar uma conta com uma participação. Do cadastro fica só a data.
- **Logs:** os erros de validação não repetem o que foi enviado, para que senhas, CPFs e respostas não apareçam em logs.
- **Segredos:** o arquivo `backend/.env` não é versionado. Use `backend/.env.example` como modelo.

Os detalhes ficam na [Política de Privacidade](trabalho%20escrito/politica_privacidade_v1.md) e na seção "Anonimato" do [README do backend](backend/README.md#anonimato).

## Situação

Em desenvolvimento, antes do piloto. O TCLE e a política de privacidade estão em revisão com o orientador. As decisões pendentes estão no fim de cada documento.

## Contato

- Carlos Henrique Camilo Ramos: carlos_camilo250@hotmail.com
- Prof. MSc. Henning Summer: henning.summer@faculdadenovaroma.com.br
