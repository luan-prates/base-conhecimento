---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Hybrid Flow"
aula: 2
titulo: "Testando o endereço de login e o retorno do code"
duracao: "05:39"
status: transcrita
conteudo_id: 11024
video_id: "2e96bc58-97ad-4896-bbcc-2159ac71999c"
temas: []
---

# Testando o endereço de login e o retorno do code

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Hybrid Flow](f328-m09-fluxo-de-auth-hybrid-flow.md)

← [Teoria do Hybrid Flow](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a01-teoria-do-hybrid-flow.md) · [Trocando code pelo access e refresh token](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a03-trocando-code-pelo-access-e-refresh-token.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui no Kikloke, na última aula, nós vimos a teoria do Hybrid Flow, vimos que é basicamente a mesma aplicação React que a gente já construiu no capítulo anterior. Então, nós só vamos fazer as incisões ali como médico necessárias para que a gente trabalhe com esse fluxo. A primeira coisa que a gente vai mudar aqui na nossa aplicação é a construção da URL de login, porque o response type vai ser a mesma coisa, eu quero o access token, porque seria o token ali para eu trocar com outras aplicações para garantir que eu estou autenticado, o id token, que vai servir principalmente para o logout, a gente faz o fluxo de logout automático sem que o usuário tenha que clicar naquele modal lá do Kikloke, e eu vou acrescentar aqui o code, tanto faz acrescentar o code antes ou depois, a questão do nonce, do state, é a mesma coisa, lembrando que, como a gente está com a aplicação front-end, essas duas proteções aqui, elas acabam sendo totalmente inseguras, porque no front-end pode acontecer qualquer coisa.

**[01:20]** Show de bola, só isso aqui já serve para a gente poder brincar. Lá naquela aula da teoria, eu não tinha feito o npm install, então, vamos fazer aqui o seguinte. Na verdade, eu tenho que entrar na pasta de authentication flow, rodar aqui com o "-d", entrar lá no app, aí eu faço o npm install só para poder formalizar esse monorepo que a gente tem aqui. Agora, no package.json raiz, vamos ter a forma híbrida, que é justamente fazer um cd na pasta, npm rendev, pronto. Somente isso.

**[02:08]** Eu não quero mexer no callback ainda, não precisa, vamos só ver o retorno, que ele, na verdade, não é um input flow só, é o hybrid. Agora, vamos pegar aqui a nossa aplicação, acredito que eu não esteja ou estou autenticado. Vamos remover todo esse procedimento aqui dos cookies. Agora, com o log preservado, com o log preservado, vamos fazer o processo de login. Ele redirecionou lá para o keycloak.

**[02:56]** Vamos ver aqui o endereço de login. Na verdade, o do keycloak, então, nós temos ali o response type com token e a id token coder. São esses três valores, foi de bola. Agora, vamos fazer a nossa autenticação. Não tem que mudar o processo do retorno ali, o que a gente vai ter que acrescentar é mais uma etapa. O hybrid flow é isso. Mas, ao analisar o retorno, que é isso que a gente quer, vamos ver aqui o callback. Se bem que o callback não vai conseguir, a gente não vai conseguir ver ele aqui.

**[03:53]** Aqui nós fizemos a autenticação. Se bem que a gente consegue ver na resposta, que ele faz um 302. Então, nós temos o state, o session state, e está aqui o code. O code veio primeiro, aí depois veio a id token e depois o access token, que está em algum lugar aqui. Access token, está aqui, achei. Então, nós temos os três carinhas. Então, o que a gente precisa fazer para terminar esse procedimento aqui do hybrid flow, é que eu tenho o login, que eu não quero mexer, eu quero deixar dessa forma aqui. Eu vou criar mais um método que vai fazer a troca ali do code pelo novo par de access token e id token.

**[04:47]** Então, pegando aqui o nosso provider, esse fluxo aqui vai ser alterado, mas esse trecho vai continuar a mesma coisa, porque quando eu fizer o login, beleza. Eu já tenho aqui os dados de autenticação, faço a mudança no estado do API content, que vai propagar essa informação para os componentes e logo depois é que eu faço a troca. Mas nesse caso, esse set state já vai permitir que o usuário entre lá no admin e comece fazendo as suas tarefas enquanto a troca está sendo feita. Depois a gente substitui pelos atuais. Então, a gente vai fazer essa implementação na próxima aula e já dá também para poder testar completamente esse fluxo pessoal.

**[05:36]** Então, é isso aí e até a próxima.

---

← [Teoria do Hybrid Flow](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a01-teoria-do-hybrid-flow.md) · [Trocando code pelo access e refresh token](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a03-trocando-code-pelo-access-e-refresh-token.md) →
