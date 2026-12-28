---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes backend"
aula: 1
titulo: "Tipos de clientes WEB"
duracao: "02:16"
status: transcrita
conteudo_id: 15724
video_id: "f2eef88e-bff7-4878-9095-e5efb6da2911"
temas: []
---

# Tipos de clientes WEB

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes backend](f428-m05-jwt-em-clientes-backend.md)

← [JWT com RSA](../m04-jwt-no-backend/f428-m04-a10-jwt-com-rsa.md) · [Overview de aplicação sessão e cookie](../m05-jwt-em-clientes-backend/f428-m05-a02-overview-de-aplicacao-sessao-e-cookie.md) →

## Transcrição

**[00:00]** Uma vez que nós vimos o JWT sendo manipulado no back-end, nós vimos como gerar, validar, renovar, nós vamos agora para a parte do cliente, ela é muito importante. Nós precisamos entender como manipular de forma adequada esse JWT. Nós vamos focar em aplicações web, porque o cliente da nossa API poderia ser uma aplicação desktop, poderia ser um dispositivo qualquer. Em aplicações web, nós podemos listar esses três tipos relevantes de clientes que se comunicariam com a nossa API. Nós vamos focar exatamente nesses dois últimos, que são Sessão e Cooks e FrontEnd, propriamente dito, que é uma aplicação que roda 100% ali no browser.

**[00:57]** Uma API stateless, que seria uma API igual a nossa, ela faria o login, pegaria esse token e como está totalmente ali do lado back-end, ela poderia armazenar em memória, num banco de dados, acaba que tudo que a gente conversar e refletir aqui em sessão e cookies já vai ser suficiente para o entendimento de como manipular numa API convencional. Mas é a questão justamente de como eu vou me comunicando com a API, passando esse token, fazendo a renovação, como que a gente poderia ter uma estrutura legal para não fazer um login novamente, permitindo que o token fosse renovado constantemente, verificando a expiração certinha, enfim. Então são esses dois tipos que nós vamos trabalhar daqui a pouco. Nós vamos ver desde o login até o logout de como manipular corretamente e com segurança token JWT e aqui no caso por exemplo de uma sessão eCookie, vai ter uma outra forma de autenticar o usuário como cliente dessa minha segunda aplicação.

**[02:09]** No caso do front-end em si, vamos ver a autenticação funcionando lá no browser.

---

← [JWT com RSA](../m04-jwt-no-backend/f428-m04-a10-jwt-com-rsa.md) · [Overview de aplicação sessão e cookie](../m05-jwt-em-clientes-backend/f428-m05-a02-overview-de-aplicacao-sessao-e-cookie.md) →
