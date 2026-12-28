---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 4
titulo: "Localstorage - validação e renovação da autenticação"
duracao: "13:22"
status: transcrita
conteudo_id: 15734
video_id: "945889f0-8919-47ad-90ae-375ec695177b"
temas: []
---

# Localstorage - validação e renovação da autenticação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Localstorage - login](../m06-jwt-em-clientes-frontend/f428-m06-a03-localstorage-login.md) · [Local storage - logout](../m06-jwt-em-clientes-frontend/f428-m06-a05-local-storage-logout.md) →

## Transcrição

**[00:00]** Agora com o login feito, nós vimos ali que o serviço criado lá atrás serviu para aqui também, e olha que ele estava sendo usado do lado server, e nós reusamos ele aqui no front-end, é a mesma coisa, fez a chamada, pegou os tokens, e nós decidimos fazer o armazenamento no local storage. Como que eu garanto que a parte da navegação que não depende mais do servidor, é somente os dados que eu busco no servidor através dessa API ou de outras, como que eu garanto que o usuário esteja autenticado? Que ele não fique navegando sem estar autenticado. É através do próprio JavaScript que está rolando ali no browser. No caso do Vue.js, tem aqui o roteamento e ele tem um evento desse router chamado de Before Router.

**[00:50]** Nós vamos receber essas três propriedades aqui, são o To, o From e aqui a navegação, para onde eu quero ir, ele vai tentar renderizar a página, de onde eu estou vindo, e o next, aquele mesmo princípio lá do express, para ele continuar a navegação. Então, eu sei de onde eu vim, para onde eu estou indo, e se eu quero continuar ou não. Então, a gente pode fazer algumas análises, por exemplo, se o meu tool name é igual a login, eu não preciso olhar nada, simplesmente faço um next com return. um logout, mesma coisa, deixa ele continuar aqui, não tem problema nenhum. Agora, nós podemos pegar tanto access token quanto refreshoken do local storage, que é a abreviação do local storage, preciso colocar o window, como coloquei de forma mais formalizada aqui no login, eu posso fazer uma verificação, se eu não tiver o AccessToken ou se eu não tiver o RefreshToken, eu já faço um redirecionamento para o login, ou posso até forçar um logout que ele vai acabar redirecionando para o login.

**[02:30]** A ideia seria exatamente essa. Ok. Aí uma vez que eu tenho esses tokens, posso fazer uma outra verificação também, a gente pode fazer várias coisas aqui, por exemplo, Client Tokenbased HTTP is expiring refresh token. Eu até não tenho o método se ele está de fato expirado, mas aqui também eu poderia fazer um logout, que eu estou até colocando melhor Aqui eu estou colocando melhor verificar se está expirado de fato. O que a gente está verificando? Se está expirando?

**[03:17]** Enfim, aí o Fresh Talking não é mais útil para a gente. Beleza. Agora, já que eu estou falando disso aqui, eu posso verar aqui o nosso HTTP com o base URL, http://localchinaaporta3000, passando o access token e fresh token. Passei as duas informações, até que o access token não é necessário, mas aí eu faço aqui a tentativa do http refresh token e aqui dá para trabalhar com async await, então aqui eu coloco async, eu vou tentar fazer então a minha renovação.

**[04:25]** Agora eu tenho que ver se eu não quebrar, eu tenho que terminar de colocar aqui o catch, pelo menos para ele não ficar chiando aqui. Então aqui eu fiz o meu refresh token, e no caso do RefreshToken, não é RefreshToken, acho que eu coloquei do RefreshToken, né? Por isso que ele estava apontando ele. Eu posso pegar aqui do login e novamente nós vamos fazer o armazenamento. Ok. Então aqui eu acho que até tenho o retorno dos tokens, eu tenho o retorno dos tokens aqui, então dá para acrescentar tokens, ok.

**[05:15]** Caso ocorra algum erro, eu posso forçar sempre o logout que ele sempre vai limpar tudo que eu tenho aqui de local storage, ou seja, vai limpar esses dois, tudo legando essa responsabilidade para ele. Então, ok, caso ele tenha feito aqui, eu posso colocar um next, que deu certo, tudo bonitinho, caso contrário, ele retorna aqui para o logout, então, Eu considero isso aqui como se fosse um middleware, mas funcionando ali no browser. Então, antes mesmo de chegar na próxima página, nós já estamos fazendo essa renovação e também garantindo que nós estamos autenticados. Então, vamos lá. Agora, com isso aqui, no logout, eu não tenho nada ainda, nós não fizemos, mas nós já temos os nossos dois tokens aqui, não temos?

**[06:11]** Então vamos acessar o barra protected e ver o que vai acontecer. Ele tentou fazer o refresh, que era o que ele deveria fazer aqui, dado que meu token de acesso tem um minuto só. A gente pode fazer uma inspeção exatamente aonde que ele está passando aqui. Então, logout não é... Não, peraí, deixa eu acessar o protected que eu quero. Então não é login, não é logout. Aí eu tenho...

**[07:00]** Os valores aqui estão errados, né? Já vi que tinha alguma coisa errada aqui. Aqui é meu case. Deixa eu me tocar. Ok. Então, vamos lá. Aí os dois têm, não pode entrar nesse if, não está expirando. Aqui, ele vai entrar. Então, ele vai fazer o refresh. E acabou acontecendo um erro aqui. Então, vamos olhar o que aconteceu.

**[07:47]** Será que a nossa API não está funcionando? É exatamente isso. Tinha feito aqui um commit da aula anterior. Então novamente... Ele vai ter que fazer o refresh. Fez o refresh e pegou a nova dupla de novo. A gente pode ver que tem os dois tokens ali. Ok, ele vai aparecer aqui a parte do protected. Olha que legal, né? Então, só para a gente poder terminar essa parte do protected. Olha que legal, né? Então, só pra gente poder terminar essa parte do protected aqui, eu posso pegar essa parte aqui, copiar pra cá, que é a parte de lógica aqui do nosso componente. Como eu falei aqui, eu não estou preocupado em como organizar, né?

**[08:46]** Ficar repetindo isso o tempo inteiro. Ficar repetindo esse código, obviamente, não seria uma boa prática aqui para a nossa aplicação. Ok. Então, aqui eu passei as duas informações. Agora, por que ele está chiando? Ah, tá. Então aqui eu passei as duas informações, agora por que ele está chiando? Ah tá, vamos colocar aqui o assertion no para ele não ficar chiando. Então, aqui esse user, eu posso criar uma referência para poder ligar, isso aqui é a reatividade do componente, isso aqui é algo do view, uso ali aquele ref, vai ser um objeto. isso aqui é a reatividade do componente, isso aqui é algo do view, uso ali aquele ref, vai ser um objeto, então quando ele mudar, ele acaba alterando o DOM do HTML.

**[09:33]** Então a partir do meu HTTP, eu posso fazer um get de barra protected, de barra protected e aqui eu vou usar o den, que eu não vou colocar o await aqui eu já recebo aqui os dados então é user ponto value igual a data eu não coloco nada direto no user eu coloco na referência na verdade esse ref aqui é um proxy pattern envolvendo esse objeto aqui. Então, no momento que ele mudar, vai aparecer ali o nome do usuário para a gente poder ver que está tudo ok. Então, vamos atualizar. Olha que legal. Então, no login novamente, vou tirar esse breakpoint daqui. Se eu fizer o login, aconteceu Vamos tirar esse breakpoint daqui. Se eu fizer o login, aconteceu um erro.

**[10:39]** Está dizendo o que está faltando um next que não foi chamado e o que está acontecendo aqui nesse router é que a gente colocou esse next aqui, mas está faltando um no final, né? Aqui a gente colocou esse next aqui, mas está faltando um no final, né? Porque se ele não entrar nesse if aqui, ele termina sem o next. Então tem que ter aqui e aqui fica o return também. Pronto. Aí está funcionando, bonitinho. Aí o que a gente tem que ficar atento é que toda chamada que é feita lá pra API é o mesmo sistema que tem lá no front-end. Nós não estávamos passando no authorization, então olha só a chamada que tá sendo feita aqui, né? Na verdade, esse aqui é a response. Eu tenho authorization, bearer com o meu token.

**[11:31]** Então, a diferença é que agora a gente está fazendo isso no browser, usando sempre o valor que está no local storage. É bem simples. E o ponto do local storage é que se eu tiver mais abas na localStorage, ele é compartilhado entre as minhas abas. Então eu continuo autenticado aqui. Então conseguimos garantir que nós estamos autenticados a partir aqui desse espécie de midor. E a questão é que eu não quero entrar nessas bibliotecas, porque cada aplicação vai ter uma, mas a verificação vai ser a mesma. Ah, a outra biblioteca não trabalha dessa forma, mas aí você vai verificar qual é a rota, se é o login e tal, vai ter uma parte centralizada que vai extrair o local storage, vai fazer essas verificações. O que muda, na verdade, vai ser só a forma de trabalhar com o framework ali. Inclusive isso aqui, se a gente quisesse, poderia até criar um serviço independente.

**[12:36]** Tira esse to fora, tira esse next fora, extrai toda essa lógica aqui e ela serviria para React, para Angular, aqui para o próprio Vue também. Então, também fizemos a nossa renovação, uma vez que ela já está pronta. Antes dessa nova navegação, eu já garanto que eu tenho os tokens para não ter que ficar esperando que o próprio serviço faça a renovação, porque nós já vimos que antes dele fazer a chamada, se eu faço qualquer chamada aqui com o make request, usando o get ou post, ele vai verificar novamente se o token está inspirado e vai fazer o refresh token. Então, concluímos essa etapa aqui.

---

← [Localstorage - login](../m06-jwt-em-clientes-frontend/f428-m06-a03-localstorage-login.md) · [Local storage - logout](../m06-jwt-em-clientes-frontend/f428-m06-a05-local-storage-logout.md) →
