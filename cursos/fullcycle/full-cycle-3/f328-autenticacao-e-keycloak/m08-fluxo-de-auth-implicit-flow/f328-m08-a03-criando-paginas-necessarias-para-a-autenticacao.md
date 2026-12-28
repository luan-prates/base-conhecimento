---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 3
titulo: "Criando páginas necessárias para a autenticação"
duracao: "06:34"
status: transcrita
conteudo_id: 11010
video_id: "0c57bf76-7ff7-45f2-b75f-f42094b33736"
temas: []
---

# Criando páginas necessárias para a autenticação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Criando projeto React SPA com Vite](../m08-fluxo-de-auth-implicit-flow/f328-m08-a02-criando-projeto-react-spa-com-vite.md) · [Criando redirecionamento para o login do Keycloak](../m08-fluxo-de-auth-implicit-flow/f328-m08-a04-criando-redirecionamento-para-o-login-do-keycloak.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos a saga aqui no Kikloke. Agora, pessoal, nós vamos construir as páginas necessárias que tem que ter na nossa aplicação SPA, para que a gente possa fazer toda a nossa autenticação nessa aplicação. Como nós estamos trabalhando aqui com React, React SPA, a gente vai usar a biblioteca React Router para poder fazer esse atinamento. A gente instala, faz uma configuração e aponta os componentes que vão acabar sendo as páginas. Agora, a gente tem que tomar o devido cuidado na hora de fazer uma instalação dentro desse package.json porque eu quero que a instalação conste aqui dentro e não no meu package.json raiz, como nós estamos trabalhando com aquele conceito de monorepo, como a gente faria a instalação dessa lib?

**[00:52]** Então, eu faço a instalação do React Router DOM, "-w implicit". Deixa eu colocar em tela cheia aqui. Opa, não é aqui. Implicit flow. É assim que está o nosso package.json? Vou só confirmar aqui, porque tem que ser esse mesmo nome aqui. Então, vou fazer aqui a instalação. Então, para ficar claro, ele instalou dentro da nossa aplicação Vite, mas ele vai jogar exatamente dentro da NodeModules global que a gente tem aqui para todo o nosso projeto.

**[01:38]** Olhando aqui para dentro, ele não colocou aqui do authentication flow, do package.json padrão. Agora, eu não quero perder muito tempo aqui com configurações e ensinar React. Não é o intuito, como vocês já sabem, em relação ao que é o nosso intuito, é entender como funciona esse fluxo de autenticação. Então, eu vou pegar aqui uma configuração que a gente vai passar aqui para o nosso componente que vai iniciar a aplicação, que vai ser aqui das rotas. Então, isso aqui vai criar o roteamento que vai ser configurado ali para a gente poder fazer toda a navegação.

**[02:28]** Então, aqui nós temos as páginas necessárias. Estou colocando apenas as que a gente vai usar para poder fazer esse fluxo. A de login, que eu batei barra login, ele vai direcionar para que coloque. A de logout, que quando eu quiser destruir a autenticação como que vai ser. A administrativa, para testar de fato se a gente só consegue acessar ali estando autenticado. E o callback, que vai acabar recebendo o redirecionamento do Key Cloak com todos os tokens envolvidos. Então, a gente vai criar todos esses componentes aqui. Então, vamos lá, login.tsx, logout.tsx, callback.tsx, e o admin, eu chamei de como?

**[03:17]** Ah, o admin não tem. Eu só coloquei o admin aqui só para ver. E tem esse private route aqui. Eu vou comentar ele, porque depois a gente vai entender o que é esse private route aqui, que é uma rota personalizada que nós vamos ter que criar. Agora, com isso aqui, eu tenho que criar um componente React, que é basicamente uma função, basicamente não, é uma função que retorna ali o HTML. Então, tem aqui o login, depois a gente se preocupa exatamente com o conteúdo. Agora, o logout.

**[04:09]** E o callback. Ele não vai dar mais erro aqui de importação, a gente importa login, importa logout, e importa callback. Tá. Aí aqui, dentro do nosso app, na verdade, eu não precisaria nem de um elemento root aqui. Daria para poder passar o router provider, que a gente importa aqui do react-routerdom, que é a biblioteca lá que faz o roteamento, e passa-se ali o router, e aqui eu fecho esse camaradinho.

**[04:54]** Esse router provider aqui, ele afastou da configuração, ele trabalha com o conceito de context, API, e serve todas as informações para toda a nossa aplicação, ele fica nesse alto nível aqui. Além disso, nós precisamos fazer uma configuração lá no bem que no main, só isso aqui já está mais que suficiente. Vamos fazer um teste, ver se está ok. Acho que eu tenho aqui no histórico. Deu nenhum erro. Então, se pôr o browser com a host na porta 3000, aí eu não tenho nenhuma rota raiz, ele vai mostrar esse 404 aqui, muito conveniente.

**[05:48]** Então, tem o login funcionando, o logout funcionando, e o callback funcionando. Beleza, show de bola. E depois vai vir aqui o nosso admin. Então, acho que ficou claro, dá bem nítido as páginas que têm que ser construídas. Então, o nosso desafio aqui é passar por essa, o logout, claro que vai ser a última parte que a gente vai fazer aqui, mas o que vai dar mais trabalho vai ser o callback, a gente vai receber esses tokens, e como que eu lidaria com essas informações, eu quero agregar também ali aquelas proteções do StageParam e do Nonce. Então, essa é a nossa pequena saga aqui nesse capítulo, pessoal. Vamos continuando a saga, é isso aí, e até a próxima.

---

← [Criando projeto React SPA com Vite](../m08-fluxo-de-auth-implicit-flow/f328-m08-a02-criando-projeto-react-spa-com-vite.md) · [Criando redirecionamento para o login do Keycloak](../m08-fluxo-de-auth-implicit-flow/f328-m08-a04-criando-redirecionamento-para-o-login-do-keycloak.md) →
