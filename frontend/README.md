# Prisma (frontend)

Site da pesquisa, feito com React 19, Vite, Tailwind CSS 4 e React Router 7. Conversa com a API do [backend](../backend/README.md).

## Como rodar

Pré-requisitos: Node.js 20+ e a API rodando. Os passos da API estão no [README do backend](../backend/README.md#como-rodar).

```powershell
cd frontend
npm install     # só na primeira vez
npm run dev     # http://localhost:5173
```

Por padrão, o site chama a API em `http://localhost:8000/api`. Para usar outro endereço, copie `.env.example` para `.env.local` e ajuste `VITE_API_URL`:

```
VITE_API_URL=http://localhost:8001/api
```

A variável entra no build: em produção, ela precisa estar definida antes do `npm run build`. A hospedagem está em [DEPLOY.md](../DEPLOY.md).

## Scripts

| Comando | O que faz |
|---|---|
| `npm run dev` | Servidor de desenvolvimento, que recarrega ao salvar |
| `npm run build` | Gera a versão de produção em `dist/` |
| `npm run preview` | Serve a pasta `dist/` para conferir o build |
| `npm run lint` | Verifica o código com o oxlint |
| `npm start` | Serve a pasta `dist/` em produção (usado no Railway), mandando qualquer rota para o `index.html` |

## Telas

| Rota | Tela | Acesso |
|---|---|---|
| `/login` | Login por CPF e senha, com "Lembrar-me" | Público |
| `/cadastro` | Criação de conta (nome, CPF, e-mail e senha) | Público |
| `/recuperar-senha` | Pede o link de redefinição pelo CPF | Público |
| `/redefinir-senha` | Nova senha, a partir do link do e-mail | Link do e-mail |
| `/inicio` | Boas-vindas, avisos e estrutura da pesquisa; ou o agradecimento, para quem já respondeu | Logado |
| `/questionario` | Termo de consentimento e perguntas | Logado |
| `/concluido` | Fim da participação | Logado |

Quem não está logado e abre uma tela restrita vai para o login. Se a sessão expirou, a pessoa volta à tela onde estava depois de entrar de novo.

## Estrutura de `src/`

| Pasta | Conteúdo |
|---|---|
| `pages/` | Uma tela por rota |
| `components/` | Peças reutilizadas: cabeçalho, rodapé, botões, campos, avisos e a janela de documentos (termo e política) |
| `contexts/AuthContext.jsx` | Sessão: login, cadastro, saída e conferência do login salvo |
| `services/` | Chamadas à API. `api.js` põe o token nas requisições e traduz os erros para português |
| `utils/` | Regras sem tela: CPF, montagem do questionário e download dos documentos |
| `conteudo/` | Texto da Política de Privacidade |

## Como funciona

- **Sessão:** com "Lembrar-me", a sessão fica no `localStorage` e o login vale 7 dias. Sem essa opção, fica no `sessionStorage` e vale 60 minutos, só na aba atual. Uma resposta 401 da API encerra a sessão.
- **Questionário:**
  - As perguntas vêm da API.
  - O frontend aplica as condições (a 2.7 depende da 1.2), monta as opções da 1.3 a partir das marcadas na 1.2, usa a ordem sorteada do bloco 5 e troca `[ferramenta]` pela ferramenta escolhida.
  - O progresso fica no `localStorage`, na chave `prisma:questionario:v2:<id do usuário>`, e só é enviado ao clicar em "Finalizar".
- **Termo de consentimento:** o diálogo aparece toda vez que a pessoa abre o questionário. A caixa de aceite só é liberada depois de rolar o termo até o fim. O início da participação é registrado no primeiro aceite.
- **Documentos no rodapé:**
  - "Termos de Uso" abre o termo, carregado da API.
  - "Privacidade" abre a política, que está em `src/conteudo/politicaPrivacidade.js`.
  - Os dois podem ser baixados em `.txt`.
  - "Contato do Pesquisador" abre o e-mail.

## Visual

As cores e as fontes ficam em `src/index.css`, no bloco `@theme`:

- a cor primária é o índigo, `primary` em `#4f46e5`;
- as fontes são Inter, para o texto, e Outfit, para os títulos.

A variante `alta:` aplica um estilo só em telas com 820 px de altura ou mais, por exemplo `alta:block`. Com ela, a tela de início mostra os detalhes extras quando há espaço e cabe sem rolagem em telas baixas.
