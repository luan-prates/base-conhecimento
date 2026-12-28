---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 5
titulo: "Definir guards de autenticação de api no laravel"
duracao: "07:25"
status: transcrita
conteudo_id: 9584
video_id: "bb7125e6-e6b5-42a3-b7c2-5478b94a56e9"
temas: []
---

# Definir guards de autenticação de api no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Instalar e configurar package de guard o keycloak](../m38-keycloak/f338-m38-a04-instalar-e-configurar-package-de-guard-o-keycloak.md) · [Autenticação da api com keycloak](../m38-keycloak/f338-m38-a06-autenticacao-da-api-com-keycloak.md) →

## Transcrição

**[00:00]** Para continuar com o nosso processo de autenticação, eu vou precisar representar o usuário de alguma forma. E para isso, embora a gente não tenha um database de usuário e nem precise dele aqui, eu poderia ter, mas não tem necessidade. Eu preciso criar o nosso módulo de user. Lembra que lá no início eu removi aquele módulo de user? Agora eu tenho que fazer aquele passo para trás e voltar e recriá-lo aqui. O que eu vou fazer? Vou dar um CTRL J, criei aqui o nosso módulo de user, vou pegar perto, criei aqui dois pontos, módulo, criei aqui o nosso módulo de user, é só para criar a nossa class, ele vai criar esse módulo de user exatamente como os outros, abrir o grande app, módulos, temos aqui o nosso user, eu vou copiar esse original do Laravel, deixa eu arrastar aqui, pegar aqui na própria documentação do Laravel, no próprio GitHub oficial do Laravel, grande app, módulos, vou copiar daqui porque ele aqui é diferente, ele, na verdade, ele extende desse Authenticable, então isso aqui é um ponto bem importante, que sem isso aqui não vai funcionar.

**[00:57]** Vou copiar isso daqui, beleza, boto aqui o nosso projeto, CTRL V, e, perfeito, o nosso módulo de user foi recriado, e isso aqui vai ser bem importante, porque toda a questão de autenticação vai passar por esse módulo de user. O que a gente precisa fazer também? Já que esse é o nosso módulo de user, nós temos que mudar agora os nossos Guards, vamos olhar aqui dentro de config, temos esse arquival, que tem todas as questões de configuração e de autenticação, então, vamos botar aqui em cima, aqui nós temos os nossos Guards Default, por default ele define o Web, posso deixar com Web, não tem problema, mas eu vou passar para API, já que o nosso projeto é API, eu passo o nosso Guard Default para API, logo ele vai pegar aquelas configurações de Guard API, que não existem ainda, então vamos clicar aqui, API, em API, nós passamos o driver, agora, como a gente instalou aquele package do PID Closed, nosso driver não vai ser sessão, a gente já vai conhecer que a API não trabalha com exceção, vai ser o PID Closed, e o nosso Provider, vai ser user mesmo, porque com users, ele vai vir aqui nos Providers, pegar user, utilizar o client, e vai pegar aquele módulo que a gente acabou de criar, então, basicamente é isso, e quando a gente for trabalhar com a autenticação, eu já vou deixar mais ou menos pronto, vou abrir aqui o nosso API, vou criar uma roda aqui, simplesmente para a gente ir testando, vou fazer aqui um Launch, Catch,

**[02:37]** vou jogar no Middle, aqui eu posso clicar em um grupo de Middle, então aqui a gente vai passar um Auth, API, então estou falando que essas rodas que estão passando pelo nosso Authenticação do API ali, nós temos o Group, passamos a função callback, e todas as rodas que estiverem aqui dentro, vão passar pelo nosso Middle Auth API, que é o que a gente precisa. Aqui, vou declarar uma roda de teste, chamada, por exemplo, me, e por hora, vou passar a função callback, e aqui eu simplesmente, vou retornar, um true, bem simples mesmo, então, praticamente, para acessar essa roda aqui, eu preciso estar autenticado, sem estar autenticado, eu não consigo acessar ela, então, com isso a gente vai conseguir agora validar se o nosso Middle, ou seja, se o nosso Guard de Autenticação Dock e Cloak já vai funcionar aqui, lembrando que esse package, ele já destruiu tudo isso para a gente, então toda a questão de Guard, etc, onde ele valida o token, onde ele pega os dados do token, do payload do token, lembrando que eu vou mostrar isso, não se preocupe.

**[04:03]** A gente vai pegar os dados desse token, e nós vamos pegar os dados do payload dele, e vamos conseguir verificar se o usuário tem ou não aquele papel, que é no caso o admin catálogo, para então conseguir fazer o que tiver que fazer aqui dentro desse nosso microserviço. Então, basicamente é isso, e a gente continua a nossa próxima aula. O que a gente precisa fazer também? Já que ele é o nosso Model User, nós temos que mudar agora os nossos Guards. Vamos olhar aqui dentro de config, temos esse arquivo alpha, que tem todas as questões de configuração e de autenticação. Então, vamos voltar aqui em cima, aqui nós temos os nossos Guards de full, por de full ele define o web, posso deixar com web, não tem problema, mas eu vou passar para API, já que o nosso projeto é API. Eu passo o nosso Guard de full para API, logo ele vai pegar aqui as configurações de Guard API, que não existe ainda, então vamos clicar aqui, em API, em API, nós passamos o driver. Agora, como a gente instalou aquele package do Qt Cloak, nosso driver não vai ser sessão, a gente já vai incluir que a API não trabalha com sessão, vai ser o Qt Cloak, e o nosso provider, vai ser users mesmo, porque users, com users, ele vai vir aqui nos providers, pegar user, e utilizar o client, e vai pegar aquele model que a gente acabou de criar.

**[05:23]** Então, basicamente é isso. E quando a gente for trabalhar com autenticação, já vou deixar mais ou menos pronto, vou abrir aqui o nosso API, vou criar uma rota aqui simplesmente para a gente ir testando, vou fazer aqui um route, catch, vou jogar no middleware, middleware, aqui eu posso aplicar um grupo de middlewares, aqui a gente vai passar um auth API, então estou falando que essas rotas que estão passando pelo nosso autenticação do API ali, nós temos o group, passamos a função de callback, e todas as rotas que estiverem aqui dentro, vão passar pelo nosso middleware auth API, que é o que a gente precisa.

**[06:11]** Aqui, vou declarar uma rota de teste, vou abrir aqui o get, chamada por exemplo me, e por hora, vou passar uma função de callback, e aqui eu simplesmente vou retornar um true, bem simples mesmo, então praticamente para acessar essa rota é que eu preciso estar autenticado, sem estar autenticado eu não consigo acessar ela, então com isso a gente vai conseguir agora validar se o nosso middleware, ou seja, se o nosso guard de autenticação do keycloak já vai funcionar aqui, lembrando que esse pkg ele já destruiu tudo isso para a gente, então toda a gestão de guard etc, onde ele valida o token, onde ele pega os dados do token, do payload do token, lembrando que eu vou mostrar isso, não se preocupe, a gente vai pegar os dados desse token, e nós vamos pegar os dados do payload dele, e vamos conseguir verificar se o usuário tem ou não aquele papel, que é no caso o admin catálogo, para então conseguir fazer o que tiver que fazer aqui dentro desse nosso microserviço.

**[07:21]** Então basicamente é isso, e a gente continua a nossa próxima aula.

---

← [Instalar e configurar package de guard o keycloak](../m38-keycloak/f338-m38-a04-instalar-e-configurar-package-de-guard-o-keycloak.md) · [Autenticação da api com keycloak](../m38-keycloak/f338-m38-a06-autenticacao-da-api-com-keycloak.md) →
