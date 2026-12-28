---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 2
titulo: "Overview da aplicação Single Page Application"
duracao: "03:37"
status: transcrita
conteudo_id: 15732
video_id: "bfc72f98-e4e0-406f-b5b8-40942f020128"
temas: []
---

# Overview da aplicação Single Page Application

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Overview de aplicação front-end](../m06-jwt-em-clientes-frontend/f428-m06-a01-overview-de-aplicacao-front-end.md) · [Localstorage - login](../m06-jwt-em-clientes-frontend/f428-m06-a03-localstorage-login.md) →

## Transcrição

**[00:00]** Nesta aula eu quero apresentar a aplicação Single Page Application que eu criei. O meu objetivo aqui não é ensinar a desenvolver o Single Page Application, não é trabalhar com uma tecnologia específica, é só pegar esse conceito e agregá-lo aqui junto com a questão de autenticação, JWT, a questão lá de armazenamento com local storage e cookies. Essa aplicação utiliza o Vue.js, que é uma das tecnologias mais utilizadas do momento. Nós temos aí também o Angular, temos o React, mais outros. Eu acredito que o Vue seja fácil de entender para quem não tem experiência também. Você não tem que aprender uma série de conceitos para começar a utilizá-lo. Então, é essa aplicação SPA Front-End aqui. Então, tudo aquilo que a gente desenvolveu durante as aulas anteriores, fica aqui dentro desse JWT App.

**[00:57]** Então, eu fiz essa separação para poder ficar mais fácil, ficar tudo num repositório só. Então, também acaba sendo uma aplicação que vai utilizar ali o Node. E até deixei aqui uma configuração da extensão do Vue.js, porque o Vue trabalha com um arquivo com a extensão .vue. Então você pode instalar a extensão Vue.js, que é oficial do time do Vue.js, aí quando se abre aqui um arquivo, eu não quero focar nisso agora, mas ele tem o syntax highlight, a parte aqui do template e a parte do script. Se você quiser brincar gerando uma aplicação com o Vue.js do zero, é só fazer o npm create view arroba latest, que ele vai gerar essa aplicação. Eu acabei tirando algumas coisas, vem algumas imagens aqui, eu deixei somente o que é necessário, e ele é uma aplicação também que vai acabar utilizando o TypeScript.

**[01:55]** Então fique atento que toda vez que você quiser fazer um comando agora, os comandos anteriores que nós fizemos, você tem que entrar na pasta JWT app, e aí faz o npm run dev, o npm dev session cook, o session stateless, enfim. Aí se eu quero fazer alguma coisa no meu SPA, eu entro nele e faço o npm run dev também, que ele já está configuradinho aqui, caso tenha que fazer a instalação da NodeMod, o npm install, aqui na raiz desse projeto, ele vai rodar um projeto aqui na 5.1.7.3. Pronto, aqui está o nosso projeto rodando. Eu tenho as páginas de login que nós vamos fazer a implementação, então um formulário muito simples de login com a opção de logout, e a parte protegida que eu deveria acessar somente se eu estivesse autenticado.

**[02:52]** Então aqui é somente a aplicação JavaScript, não tem servidor. Ela vai se comunicar lá com a nossa API que tem a parte da autenticação. Aqui já tem todo o cenário, quando se faz as mudanças aqui na source, ele já vai atualizando o mesmo sistema. Inclusive até utiliza aqui uma tecnologia bem famosa chamada Divit. Então, o nosso objetivo é implementar as três páginas aqui, que são componentes, é o conceito de componentes, e ver como que a gente lida com essa autenticação, como que faz login, logout, o armazenamento e também a renovação do token.

---

← [Overview de aplicação front-end](../m06-jwt-em-clientes-frontend/f428-m06-a01-overview-de-aplicacao-front-end.md) · [Localstorage - login](../m06-jwt-em-clientes-frontend/f428-m06-a03-localstorage-login.md) →
