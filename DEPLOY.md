# Hospedagem no Railway

Este é o passo a passo para colocar o Prisma no ar. O projeto no Railway tem três serviços:

| Serviço | O que é | Configuração |
|---|---|---|
| **Postgres** | Banco de dados do próprio Railway | Nenhuma |
| **API** | Pasta `backend/` (FastAPI) | [`backend/railway.toml`](backend/railway.toml) |
| **Site** | Pasta `frontend/` (React, servido com `serve`) | [`frontend/railway.toml`](frontend/railway.toml) |

Os e-mails (recuperação de senha e resultado da pesquisa) saem pelo **Brevo**. A API manda por HTTP porque o Railway bloqueia conexões SMTP nos planos Trial e Hobby.

## 1. Brevo

1. Crie uma conta em https://www.brevo.com. O plano gratuito envia até 300 e-mails por dia.
2. **Remetente:** em *Senders, Domains & Dedicated IPs* → *Senders*, adicione o endereço que vai aparecer como remetente e confirme pelo link que chega nele.
   - Se tiver um domínio próprio, valide o domínio (registros DNS indicados pelo Brevo): os e-mails caem menos no spam.
   - Um endereço gratuito (Hotmail, Gmail) também funciona, mas é mais provável que as mensagens vão para o spam.
3. **Chave da API:** em *SMTP & API* → *API Keys*, gere uma chave (começa com `xkeysib-`). Guarde-a: ela só aparece uma vez.
4. **IPs autorizados:** o Brevo pode bloquear chamadas de IPs desconhecidos, e o Railway não tem IP fixo nos planos mais baratos. Em *Security* → *Authorised IPs*, desative o bloqueio. Se os e-mails não saírem e o log da API mostrar `HTTPStatusError`, comece por aqui.

## 2. Railway

1. Crie uma conta em https://railway.com, entrando com o GitHub.
2. *New Project* → *Deploy from GitHub repo* → escolha `prisma-tcc`. O serviço criado vai ser a **API**.
3. No projeto, *Create* → *Database* → *PostgreSQL*.
4. Na API, em *Settings*:
   - *Root Directory*: `/backend`
   - *Config file path*: `/backend/railway.toml`
   - *Networking* → *Generate Domain*. Anote o endereço, por exemplo `https://prisma-api.up.railway.app`.
5. *Create* → *GitHub Repo* → `prisma-tcc` de novo. Esse vai ser o **Site**. Em *Settings*:
   - *Root Directory*: `/frontend`
   - *Config file path*: `/frontend/railway.toml`
   - *Networking* → *Generate Domain*. Anote o endereço, por exemplo `https://prisma.up.railway.app`.

### Variáveis da API

Em *Variables* da API (troque os endereços pelos que você anotou):

| Variável | Valor |
|---|---|
| `DATABASE_URL` | `${{Postgres.DATABASE_URL}}` (o Railway preenche sozinho) |
| `SECRET_KEY` | Uma chave nova, gerada com `python -c "import secrets; print(secrets.token_urlsafe(48))"`. Não reaproveite a do `.env` local. |
| `CORS_ORIGINS` | `["https://prisma.up.railway.app"]` (endereço do site, sem `/` no fim) |
| `FRONTEND_URL` | `https://prisma.up.railway.app` |
| `CABECALHO_IP_REAL` | `X-Real-IP` |
| `BREVO_API_KEY` | A chave do Brevo |
| `EMAIL_REMETENTE` | `Pesquisa Prisma <remetente-validado@exemplo.com>` (o endereço validado no Brevo) |

`CABECALHO_IP_REAL` serve para o limite de pedidos de recuperação de senha (10 por IP a cada 15 minutos). Atrás do proxy do Railway, todas as requisições chegam com o mesmo IP, e sem essa variável todo mundo dividiria o mesmo limite.

### Variáveis do Site

| Variável | Valor |
|---|---|
| `VITE_API_URL` | `https://prisma-api.up.railway.app/api` (endereço da API + `/api`) |

Essa variável entra no build. Se mudar, faça um novo deploy do Site.

### O que acontece a cada deploy

- **API:** ao iniciar, roda `python -m app.implantar`, que aplica as migrações do Alembic e carrega o questionário, e só depois sobe o `uvicorn`. As duas etapas podem rodar de novo sem duplicar nada. O Railway só troca a versão quando `/api/health` responde.
- **Site:** roda `npm run build` e serve a pasta `dist/` com `npm start`. Qualquer rota (por exemplo `/inicio` ou o link de redefinir senha) devolve o `index.html`.
- Um `git push` na branch `main` faz o deploy dos dois serviços.

## 3. Conferir

1. `https://<api>/api/health` responde `{"status":"ok"}`.
2. O site abre e o cadastro funciona.
3. "Esqueci a senha" envia o e-mail e o link abre a tela de nova senha.
4. Peça a recuperação 11 vezes seguidas: a 11ª deve dar "Muitos pedidos". Se der já na primeira tentativa de outra pessoa, o `CABECALHO_IP_REAL` não está funcionando. Confira nos logs da API se o cabeçalho `X-Real-IP` chega.

## Trocar a versão do questionário

A carga a cada deploy só acrescenta perguntas novas. Se a versão nova tirar ou renumerar perguntas (como a v3), a API para com `VersaoDiferente` em vez de misturar as duas versões, e o Railway mantém no ar o deploy anterior.

Para trocar de versão **antes de a coleta começar** (a troca apaga todas as participações e respostas; as contas ficam):

1. Na API, em *Variables*, crie `RECARREGAR_QUESTIONARIO` com a versão do código, por exemplo `v3` (a constante `VERSAO` de `backend/app/questionario_v3.py`).
2. Faça o push do código novo, ou o *Redeploy* se ele já estiver no GitHub.
3. Nos *Deploy Logs* da API, confira a linha `Questionário trocado para v3: ...`.
4. Apague a variável. Esquecida, ela não faz nada: o banco já está na versão pedida, e um valor diferente da versão do código é ignorado.

Alternativa, com acesso externo ao banco (TCP Proxy do Postgres ligado): na pasta `backend`, com `DATABASE_URL` apontando para a `DATABASE_PUBLIC_URL`, rode `.\.venv\Scripts\python -m app.recarregar_questionario` (simulação) e depois com `--confirmar`.

## Encerrar a coleta

Na API, em *Variables*, crie `COLETA_ENCERRADA` com o valor `true`; o Railway faz o redeploy sozinho. A partir daí:

- a API recusa cadastros e qualquer gravação de respostas (iniciar, salvar e concluir), com o erro 403 "A coleta de respostas da pesquisa foi encerrada.";
- o site mostra "Coleta encerrada" no lugar do cadastro, e na tela de início de quem ainda não tinha concluído;
- login, recuperação de senha e a tela de agradecimento de quem já respondeu continuam funcionando.

Para reabrir, apague a variável.

## Custos e dados

- O Railway não tem plano gratuito permanente: há um crédito de teste, e depois o plano Hobby custa cerca de US$ 5 por mês (confira o preço atual no site).
- **Região:** escolha a região dos serviços em *Settings* → *Deploy* → *Region*. Nenhuma fica no Brasil. Isso é transferência internacional de dados pela LGPD (art. 33); está registrado como pendência 7 em [politica_privacidade_v1.md](trabalho%20escrito/politica_privacidade_v1.md).
- **Backup:** os dados ficam no volume do Postgres do Railway. Antes de encerrar o projeto, exporte as respostas, por exemplo com `pg_dump` usando a `DATABASE_URL` pública do serviço Postgres.
