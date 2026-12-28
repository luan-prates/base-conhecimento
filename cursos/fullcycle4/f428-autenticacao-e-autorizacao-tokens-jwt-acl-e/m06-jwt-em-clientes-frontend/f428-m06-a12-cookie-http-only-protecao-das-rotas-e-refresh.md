---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 12
titulo: "Cookie http only - proteção das rotas e refresh token no front-end"
duracao: "11:19"
status: transcrita
conteudo_id: 15742
video_id: "a7f85722-e1c6-4672-8586-52aa780f0dae"
temas: []
---

# Cookie http only - proteção das rotas e refresh token no front-end

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Cookie http only - login no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a11-cookie-http-only-login-no-front-end.md) · [Cookie http only - logout no back-end e front-end](../m06-jwt-em-clientes-frontend/f428-m06-a13-cookie-http-only-logout-no-back-end-e-front-end.md) →

## Transcrição

**[00:00]** Depois de ter feito o login no front-end, agora vamos para a parte para proteger as rotas aqui da nossa aplicação SPA e também poder acessar a rota que precisa de estar autenticado, que é esse Protected View aqui. Então, a primeira coisa que nós vamos fazer é chegar lá naquele router, tem a lógica ali que verifica se eu estou autenticado e também faz até o refresh. Então, eu vou deixar também toda essa parte aqui em comentário, se você depois quiser habilitar com localStorage. Ok. LocalStory. Então agora vamos para o outer, before it, aí eu vou colocar aqui um async que tem o to, from, e o next.

**[01:00]** Pronto. As duas primeiras partes vão continuar a mesma coisa, porque se eu estou acessando login ou logout, não preciso verificar, são dois endereços que eu não preciso estar autenticado. Mas a partir de agora, posso fazer algumas verificações, eu quero pegar aqueles dois valores que estão armazenados aqui, os dois valores de expiração dos tokens. Então vou criar uma variável para poder fazer um parseInt em localStorage.getItem, item passando o valor. Aí aqui eu vou colocar a interrogação ali para o TypeScript não chiar para mim. E aí eu faço isso para o RefreshToken também. Eu não tenho acesso aos tokens, eu só vou ter acesso às datas de expiração. Então eu já posso verificar se eu não tiver data de expiração de token e eu não tiver também data de expiração do refreshToken, que é pior ainda, eu posso ir lá para o logout.

**[02:19]** Então, key return. Ok. Se passou desse if, eu tenho as duas informações então vamos criar aqui o http com new client cookie http only passando base url http 2.0.0 localhost na porta 3000 aí eu tenho as duas informações que são passadas aqui. E aí o que eu posso verificar? Dentro desse serviço que nós criamos, eu tenho um método, olha, que ele verifica se eu coloquei separado, se o access token está expirado, se o fresh token está expirado, se o fresh token está expirado.

**[03:07]** Eu estou considerando aqueles 30 segundos de período de graça, né? Então, eu posso verificar aqui, ó. Se HTTP is access token está expirando, aí eu faço um try para poder tentar fazer a renovação. Então, await http do refresh, e aí eu tenho que atribuir as duas informações aqui novamente eu estou falando que isso aqui poderia virar um serviço um pouco melhor não estou preocupado com certas práticas precisava ficar fazendo essa duplicação de código aqui mas aí eu tenho que fazer um next caso contrário deu zika aqui, infelizmente é logout.

**[04:09]** Logout com return. E aqui no final tem um next. Aqui eu posso colocar um return também, que ele vai aqui ou aqui, se ele não entrar no if, ele vai aqui. Então, essa aqui é a nossa política, estou lidando com as duas informações. Então, estou considerando dentro do meu serviço, se elas estiverem como zero, que ela está expirada. Ou eu poderia até falar se eu não tenho ela também, poderia ser. Mas aqui, eu já estou fazendo a verificação do zero aqui em cima, então isso normaliza a nossa questão ali.

**[05:02]** Pronto. Então aqui no protected agora, deixa eu só voltar aqui para poder chamar atenção numa coisa. Eu não preciso manipular tokens, né? Só fiz um fresh token, se deu certo, armazeno as duas informações. Em contrapartida aqui se torna... a gente tem o mesmo número de linhas, mas a preocupação acaba sendo menor. Então vamos pegar essa parte aqui que vai ser para o local storage local storage então vamos criar o nosso HTTP do nosso novo serviço eu vou fazer a importação dele aqui então, aqui nós passamos tanto essa informação quanto aquelas outras duas informações.

**[06:09]** E eu tenho certeza que eu tenho elas porque esse nosso espécie aqui de middle já fez a verificação. Então, aqui eu passo a inspiração dos dois tokens. Aqui é o meu formatador, deixa eu colocar um view para ele formatar. Então, aqui eu faço o HTTP GET da mesma forma. Vamos testar isso aqui, depois eu quero mostrar a parte que está fazendo a chamada aqui do GET, que ela é um pouquinho diferente do serviço que é o token-based, que faz a passagem dos tokens de forma manual. Então, ok. Eu tenho que fazer uma mudança também, que eu tinha comentado aqui do barra protected.

**[07:03]** Então, ótimo. Aí quando eu fizer o login, estou devidamente autenticado. Nós podemos ver aqui que é passado na request o access token somente. Enquanto esse access token está sendo invalidado, que ele vai durar apenas um minuto, eu quero mostrar justamente a parte do make request, que ela vai ser um pouquinho diferente também do refresh ali. para que eu verifique se o token de acesso está expirado.

**[07:50]** Se ele estiver expirado, vou tentar fazer o refresh. O refresh vai ser... Inclusive, isso aqui está errado. Vou colocar do same orange, é include também. Ele vai fazer a chamada fazendo o envio da credencial, se não tiver ok vai lançar o erro, e aí ele atualiza aqui os dois valores dos tempos de expiração, eu tenho dois métodos aqui que vão receber o token. Na verdade isso aqui está até para... é porque tem as duas variáveis, mas estaria para poder fazer um método mais abstrato aqui, mas não tem problema. Eu tenho os dois métodos que vão guardar ali o timestamp multiplicando por 1000.

**[08:41]** Então, fiz o armazenamento dos dois novos valores. Então, se eu fizer o refresh, beleza. Aí eu faço o fat, então, com aquele token novo ali, utilizando o include mais uma vez. E aí eu vejo, se eu tiver ainda um 401 com o requires-alf, eu vou tentar fazer o refresh mais uma vez. E aí eu vejo, se eu tiver ainda um 401 com requires-alph, eu vou tentar fazer o refresh mais uma vez. E depois refaço a minha chamada novamente. Agora, um detalhe até que eu não coloquei aqui, quando eu faço esse refresh token, o mais aconselhável seria a gente colocar o armazenamento do local storage, porque se eu estou fazendo a chamada aqui, ele pode ter renovado o token, eu não tenho refletido no local storage os tempos de expiração, os novos tempos de expiração, inspiração, os novos tempos de inspiração, mas depois a gente faz esse ajuste. Mas a mudança é justamente essa de eu não preciso manipular os tokens, só coloco esse include ali, enfim. Agora, se eu fizer aqui um update, tá vendo que ele fez aqui o refresh antes de fazer a minha chamada então eu tenho o refresh token que foi enviado aqui foi enviado somente o refresh token porque o meu access token meu cookie já tinha expirado então até a minha requisição é menor, aí ele me volta os dois

**[10:21]** novos que são armazenados ali aí eu tenho aqui os meus dois novos CUCs. Aí assim a gente tem essa proteção aí de forma automática. Então acaba simplificando, mas tem que tomar esses cuidados. Sempre a gente tem que usar o include aqui porque são dois endereços diferentes. Agora, se eu tivesse um SPA rodando no mesmo endereço da minha API, eu não precisaria daquele include, poderia ser um cm-orange e aqui poderia ser o strict. E é essa a situação que a gente tem que entender. Se muda o contexto, você precisa se perguntar se as informações precisam ser as mesmas. Então, muda o contexto, muda as informações de armazenamento do cookie.

**[11:11]** Aí é muito importante mesmo que esteja um HTTP only para não ficar acessível quando estiver com HTTPS.

---

← [Cookie http only - login no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a11-cookie-http-only-login-no-front-end.md) · [Cookie http only - logout no back-end e front-end](../m06-jwt-em-clientes-frontend/f428-m06-a13-cookie-http-only-logout-no-back-end-e-front-end.md) →
