---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes backend"
aula: 2
titulo: "Overview de aplicação sessão e cookie"
duracao: "02:57"
status: transcrita
conteudo_id: 15725
video_id: "90227bbd-cc8f-4d33-9d01-69980fba033a"
temas: []
---

# Overview de aplicação sessão e cookie

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes backend](f428-m05-jwt-em-clientes-backend.md)

← [Tipos de clientes WEB](../m05-jwt-em-clientes-backend/f428-m05-a01-tipos-de-clientes-web.md) · [Testando aplicação session e cookie](../m05-jwt-em-clientes-backend/f428-m05-a03-testando-aplicacao-session-e-cookie.md) →

## Transcrição

**[00:00]** É muito comum pensarmos em clientes dessa nossa API LQM-HJWT como um front-end lá com o single page application, utilizando as últimas tecnologias da moda, como React, Angular e Vue. Mas eu posso ter uma aplicação tradicional, seção e cookie, em que ela vai usar a nossa API como autenticação do usuário. Então, esse processo começa com o usuário acessando aqui o browser e ele envia as credenciais aqui para o Client1 que vai fazer o login. Esse login vai retornar os tokens para a nossa aplicação. E como é uma aplicação que está trabalhando com sessão é cookie, então ela vai gerar uma sessão que pode ser armazenada de várias formas, arquivo, banco de dados, memória, enfim, como aqui não entramos nessa seara, mas esses tokens vão ser armazenados na sessão. Então é gerado aqui a partir dessa seção no servidor um cookie no browser. Relativo a essa seção aqui, então toda vez que o usuário fizer alguma coisa aqui no browser, requisitar uma nova página, os cookies são enviados. Então é comparado ali o ID do cookie da sessão com a sessão que eu tenho, então isso garante que o usuário está autenticado, não preciso ficar consultando aqui a minha API de ALF para saber se ele está autenticado ou não.

**[01:39]** Mas eu tenho os tokens armazenados aqui na minha sessão, porque a minha API ali não é só de autenticação, ela tem outras coisas, tem as suas regras de negócio, tem o serviço core lá. Então, toda vez que o usuário fizer alguma coisa, necessitar buscar alguma coisa nessa minha API, a gente passa o token lá naquele header authorization. passa o token lá naquele header authorization. E aí, o client pega o resultado, monta a página como ele tem que fazer e retorna aqui para o browser. Uma vez que a gente armazena esses dados aqui na sessão, eu tenho refresh token também, se for necessário fazer a atualização dos tokens, é atualizado, tem a operação de refresh token e vou atualizando a minha sessão ao longo do tempo.

**[02:32]** Então, na verdade, uma vez estabelecido o login, o que mantém o usuário autenticado a princípio é a sessão e o cookie. Claro que se eu tiver tokens que não são válidos mais, então eu tenho que fazer o processo de forçar o login novamente. Mas esse cenário aqui é um cenário perfeitamente comum e nós vamos ver ele na prática na próxima aula.

---

← [Tipos de clientes WEB](../m05-jwt-em-clientes-backend/f428-m05-a01-tipos-de-clientes-web.md) · [Testando aplicação session e cookie](../m05-jwt-em-clientes-backend/f428-m05-a03-testando-aplicacao-session-e-cookie.md) →
