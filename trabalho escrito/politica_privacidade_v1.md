# Política de Privacidade — versão 1

**Uso:** link "Privacidade" no rodapé do site (janela com download em .txt). A caixa de aceite do termo cita o "Termo de Uso e Política de Privacidade".
**Versão:** 1, para revisão do orientador (27/11/2026)
**Fonte no sistema:** `frontend/src/conteudo/politicaPrivacidade.js`. Ao mudar o texto, mantenha os dois arquivos iguais.

---

Esta política explica quais dados o Prisma coleta, para que eles servem e como são protegidos. O Prisma é o sistema da pesquisa "Delegação a agentes de programação e autonomia percebida para programar sem IA: um estudo com estudantes e profissionais", Trabalho de Conclusão de Curso de Carlos Henrique Camilo Ramos em Ciência da Computação na Faculdade Nova Roma (Recife), sob orientação do Prof. MSc. Henning Summer. O pesquisador é o responsável pelos dados.

Ela complementa o Termo de Consentimento Livre e Esclarecido, que você lê antes de começar o questionário.

## Dados da conta
Para criar a conta, você informa nome, CPF, e-mail e senha. Também guardamos a data do cadastro, sem a hora, e a informação de que você já participou (sim ou não).

A senha nunca é guardada como você a digitou: o sistema guarda apenas uma versão criptografada (hash Argon2), que não pode ser revertida.

## Para que usamos os dados da conta
- CPF: impedir que a mesma pessoa responda ao questionário mais de uma vez.
- E-mail: recuperar a senha e enviar o resultado da pesquisa.
- Nome: cumprimentar você nas telas do sistema.

Os dados da conta nunca entram na análise, não são vendidos nem compartilhados, e não são usados para nenhuma outra finalidade.

## Respostas do questionário
As respostas são gravadas separadas da conta. Ao finalizar, o sistema apaga a ligação entre a conta e as respostas, e passa a guardar só a informação de que você já participou. Daí em diante, nem o pesquisador consegue saber quais respostas são suas.

Junto com as respostas ficam o horário de início e de fim, o tempo de resposta e a ordem em que algumas perguntas apareceram. Esses dados também ficam sem ligação com a conta.

Os resultados são apresentados só de forma agregada, como porcentagens e médias. Trechos das respostas abertas podem ser citados no trabalho, sem nada que identifique quem os escreveu.

## O que fica no seu navegador
O Prisma guarda no seu navegador apenas:
- a sessão de login. Com "Lembrar-me" marcado, ela continua salva depois de fechar o navegador; sem essa opção, acaba quando a aba é fechada;
- o rascunho das respostas, para você continuar de onde parou. Ele é apagado ao finalizar.

O Prisma não usa cookies de rastreamento, anúncios nem ferramentas de análise de terceiros.

## Segurança
A comunicação com o servidor é protegida, o acesso às respostas exige login e as senhas são guardadas criptografadas. Para evitar abusos, o servidor conta por alguns minutos as tentativas de login e de recuperação de senha de cada endereço IP; essa contagem fica só na memória e não é gravada.

Os e-mails de recuperação de senha e do resultado da pesquisa são enviados por um serviço de e-mail, que recebe apenas o seu endereço e a mensagem.

## Quem tem acesso e por quanto tempo
Somente o pesquisador e o orientador têm acesso aos dados. As respostas anônimas poderão ser guardadas por tempo indeterminado; como não identificam ninguém, isso não expõe você. Os dados da conta serão apagados [prazo a confirmar, ex.: depois do envio do resultado da pesquisa].

## Seus direitos
Pela Lei Geral de Proteção de Dados (Lei nº 13.709/2018), você pode pedir a qualquer momento para confirmar quais dados da sua conta guardamos, corrigi-los ou apagá-los, e retirar o seu consentimento. Basta escrever para o e-mail do pesquisador.

Se você desistir antes de finalizar, nenhuma resposta sua é enviada. Depois de finalizar, as respostas não podem ser apagadas individualmente, porque não podem mais ser associadas a você.

## Contato
Pesquisador: Carlos Henrique Camilo Ramos, carlos_camilo250@hotmail.com.
Orientador: Prof. MSc. Henning Summer, henning.summer@faculdadenovaroma.com.br.

## Alterações
Se esta política mudar, a nova versão aparece neste mesmo link.

---

## Pendências (decidir com o orientador)

1. **Prazos de guarda:** os mesmos do TCLE (pendência 3 de `tcle_v1.md`). Respostas anônimas: tempo indeterminado (decidido). Falta o prazo dos dados da conta. Os dois textos precisam dizer a mesma coisa.
2. **HTTPS:** a política diz que a comunicação com o servidor é protegida. A hospedagem prevista (Railway) publica com HTTPS automaticamente; confirmar quando o site estiver no ar.
3. **Serviço de e-mail:** escolhido o Brevo (empresa francesa, sujeita ao GDPR). A política ainda fala em "um serviço de e-mail" sem nome; avaliar se vale citar.
4. **Base legal (LGPD):** o texto assume o consentimento (art. 7º, I). Para pesquisa, há também o art. 7º, IV (estudos por órgão de pesquisa), que exige anonimização sempre que possível. Confirmar com o orientador qual citar.
5. **Pedidos de exclusão da conta:** hoje não há botão para isso; o pedido é feito por e-mail e atendido manualmente no banco. Avaliar se basta.
6. **E-mails de contato:** resolvido (pesquisador e orientador).
7. **Transferência internacional (LGPD, art. 33):** o Railway guarda os dados em servidores fora do Brasil (EUA, Europa ou Ásia, conforme a região escolhida), e o Brevo envia os e-mails a partir da Europa. Isso afeta os dados da conta (nome, CPF, e-mail); as respostas anônimas não identificam ninguém. Decidir com o orientador se a política e o TCLE devem dizer isso.
