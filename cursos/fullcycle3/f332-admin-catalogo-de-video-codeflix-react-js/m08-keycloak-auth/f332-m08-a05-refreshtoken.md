---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Keycloak (Auth)"
aula: 5
titulo: "refreshToken"
duracao: "07:38"
status: transcrita
conteudo_id: 10690
video_id: "3afa9557-3718-49d3-a126-2d3bd061ee8a"
temas: []
---

# refreshToken

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Keycloak (Auth)](f332-m08-keycloak-auth.md)

← [KeycloakProvider](../m08-keycloak-auth/f332-m08-a04-keycloakprovider.md) · [ProtectedRoutes](../m08-keycloak-auth/f332-m08-a06-protectedroutes.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Vamos aqui galera, dar continuidade, agora falta muito pouco, tá? Eu quero mostrar pra vocês como é que a nossa aplicação, ela já tá funcionando da verdade, porque acho que da última aula não deu muito tempo de mostrar. Mas basicamente, olha o que que acontece. Vamos ver aqui comigo, tá? Rapidinho. Eu vou setar o nosso usuário aqui e compartilhar minha tela em um minuto. Com você, olha só. Então, essa é a nossa aplicação, tá? E eu estou logado. Então, eu vou fazer o que agora? Eu vou vir aqui, vou deletar os cookies da minha aplicação, vou dar o clear site data aqui dentro da aba de application do meu browser.

**[00:50]** E olha o que que acontece, eu sou redirecionado pra página padrão de login do Kiklook. E pra logar, de acordo com o meu usuário, então eu vou vir aqui. Aqui o, opa, deixa eu voltar aqui. Esse aqui é o usuário, aqui a gente tá logando no servidor do Kiklook. Não é na nossa aplicação, eu queria só mostrar isso aqui pra vocês. Onde, aqui dentro de users, né, vamos ver todos os usuários, eu tenho um usuário chamado Vitor. E aí a gente tem todos os créditos reais e a gente tem o password dele. Então, aqui agora, essa é a nossa aplicação. O que que eu vou fazer? Eu tenho o meu usuário Vitor. Com o password dele. Opa.

**[01:47]** Perfeito. E aí, o que que acontece? Agora a minha aplicação já está redirecionando quando o usuário não está apto pra performar nenhuma ação. Olha só que legal. Vamos fazer aqui o caso agora de quando você quer que o token expire, né, de tanto em tanto tempo, que você faça o refresh daquele token. Pra isso, a gente vai ver aqui no nosso provider do Kiklook. A gente tinha feito essa função aqui dentro do nosso UserEffect, que tá quando o token expirar no Kiklook. Eu tô retornando NULL. E a gente vai criar uma função agora de updateToken. Então, aqui dentro, a gente vai ter uma função. Vou até retornar aqui que a gente já tinha.

**[02:32]** E, dentro dessa função, a gente vai performar o nosso update. Então, aqui eu criei uma função chamada updateToken. Então, ela recebe um parâmetro chamado refresh. Se o meu refresh for true, ou seja, se eu estiver aqui na hora de atualizar o meu token dentro do Kiklook, ele vai chamar o Kiklook.updateToken, passando aqui esse parâmetro. Esse parâmetro aqui é a validade mínima em números. Então, basicamente, a gente seta aqui de quanto em quanto tempo o meu token vai expirar. E aí, como ele é uma promise, a gente vai puxar um valor novo, vai trazer um valor novo pro nosso token.

**[03:17]** E aí, se o nosso token for atualizado com sucesso, com essa variável refresh, a gente vai setar dentro da nossa store o valor novo do token. Então, isso é pra que a minha aplicação continue validando aqui o nosso token de tanto em tanto tempo pra que eu não corra o risco de estar aqui com um token sem data de expiração e também que eu não corra o risco de não conseguir revalidar esse meu token enquanto eu estiver utilizando a nossa aplicação. Beleza? Então, basicamente, agora eu posso utilizar a nossa aplicação sem problema nenhum. E aí, o legal é que aqui dentro da aplicação agora, a gente já tem acesso basicamente ao token. E aí, o que a gente pode fazer agora com isso?

**[04:04]** A gente pode atualizar todos os nossos endpoints pra eles refletirem isso. Então, uma das coisas que a gente quer fazer agora é poder trazer também todas essas informações do meu token pra todos os outros requests. Então, vamos entender o que eu quero dizer com isso. Vou simplesmente compartilhar novamente aqui a aplicação. O meu servidor está rodando independente do meu back-end. Então, se eu vier aqui em inspect, vou dar uma atualizada aqui. Olha só, vou desabilitar aqui o meu profiling, porque a gente vai voltar pra isso dele agora. Vou voltar aqui somente pro network. E olha o que vai acontecer. Se eu clicar em criar um novo vídeo, ou se eu voltar aqui e vier pra categorias, a gente pode puxar aqui.

**[04:56]** Todos esses requests estão passando direto na minha API, sem mandar um token de autenticação. Se você já lidou com um nominal, você sabe que o token de autenticação é super necessário. Não tem como a gente fazer esses requests, e se a gente não está autorizado a fazê-los. Então, pra prevenir isso, a gente vai vir aqui agora. E a primeira coisa que eu vou fazer, dentro do meu API Slice, eu vou importar aqui a configuração do Kiklo. A gente tem o nosso Kiklo config, tá bom? E aí, dentro do nosso Kiklo config, como eu falei pra vocês, ele é um singleton. Eu vou adicionar aqui, depois do nosso FetchBaseQueryBaseURL, eu vou adicionar mais um carinha, que ele vai checar. Então, vou dar um enter aqui, vou dar um enter aqui também.

**[05:42]** E aqui a gente vai fazer uma verificação. Se eu tiver um Kiklo.token, ou seja, se eu estiver autenticado com um token, eu vou agora setar o meu header, meu header de autorização, com o nome authorization, bearer e o valor do meu token. E aí a gente dá um return aqui, de header. Eu vou inclusive corrigir isso aqui, porque a gente está setando isso dentro do objeto em si, não é?

**[06:31]** Tá, ele vem aqui, prontinho. Então a gente tem essa chave prepareHeaders, né? Dentro de FetchBaseQuery, e aí a gente vai receber um header, que a gente pode manipular ele. E aí, o que eu estou dizendo? Eu estou dizendo que se houver um token no meu Kiklo, ou seja, se eu estiver autenticado com um token na minha aplicação, ele vai setar o token no header de todas as requisições subsequentes. Ao fazer isso, as nossas chamadas... Olha só, eu acabei de chamar aqui categoria, né? E olha só o token da minha sessão, né? Do cookie, tá tudo aqui. E agora a gente tem um token de autenticação dentro do meu header. E aí, com isso, a gente consegue agora fazer as nossas chamadas para a API passando o nosso token nas requisições, beleza?

**[07:22]** Então é isso. Galera, eu espero que você tenha gostado, me fala aí o que você achou. Se ficou alguma dúvida, me manda nos comentários, tá? Me adicione em todas as redes sociais, é vitormlnk em todas elas. Eu vou ficando por aqui, e eu vejo você no próximo. Até mais.

---

← [KeycloakProvider](../m08-keycloak-auth/f332-m08-a04-keycloakprovider.md) · [ProtectedRoutes](../m08-keycloak-auth/f332-m08-a06-protectedroutes.md) →
