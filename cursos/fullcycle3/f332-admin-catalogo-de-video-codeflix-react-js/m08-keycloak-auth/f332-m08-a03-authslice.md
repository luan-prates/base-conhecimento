---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Keycloak (Auth)"
aula: 3
titulo: "authSlice"
duracao: "06:28"
status: transcrita
conteudo_id: 10688
video_id: "4d25642c-53c5-41b5-986b-eeef6cf52634"
temas: []
---

# authSlice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Keycloak (Auth)](f332-m08-keycloak-auth.md)

← [Keycloak config](../m08-keycloak-auth/f332-m08-a02-keycloak-config.md) · [KeycloakProvider](../m08-keycloak-auth/f332-m08-a04-keycloakprovider.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Vamos dar aqui continuidade no nosso módulo de autenticação, um módulo bem legal, que a gente vai editar aqui agora o que vai acontecer depois que a gente criou a nossa configuração com Cloak. O próximo passo é começar a utilizá-la, né? Então, vamos fazer isso agora. O próximo passo que eu quero trazer pra gente aqui, vamos ver aqui, tá? Primeiro eu tenho que entender como é que isso funcionaria dentro da minha aplicação, né? Então, eu sempre gosto de, depois que eu configuro essas coisas, eu vou vir aqui, e agora dentro das minhas features eu vou adicionar um folderzinho, né? Eu já fiz isso, mas você fica à vontade, eu criei uma partinha chamada Out, e dentro dela eu criei um Slice pra gente criar o nosso Slice de autenticação, ou seja, eu já quero deixar a estrutura básica pronta pra que a gente conecte com o nosso Redux, né?

**[00:55]** Que essas informações de autenticação estejam na nossa Store, porque a partir daí a gente vai poder disparar algumas actions, que vai ser pra guardar o token, né? Pra guardar as informações do usuário, aliás, porque o token ele é stateless, e pra informar pra minha aplicação quando o usuário tá logado, quando o usuário não tá logado. Beleza? Então, vamos aqui comigo, muito rapidinho, a gente vai fazer isso porque é bem da hora. Então aqui a gente vai dar um Create Slice, import no Create Slice, e a gente só vai precisar dele, na verdade, então eu posso até vir aqui. Então aqui dentro do toolkit eu vou só remover esse payload de actions, a gente não vai estar utilizando esse U aqui, e a gente vai dar um import no nosso RootState.

**[01:43]** Olha só que legal. A partir daí, o que a gente vai fazer, a gente vai criar o nosso initial state, e aí o nosso initial state vai estar um isAuthenticated. No caso, isAuthenticated, perfeito. E se o usuário está autenticado, vai ser a nossa variável de controle, aqui eu vou ter um isLoading, por que não? Caso aqui, isLoading. Aqui eu vou ter o token. Então a gente vai ter um token, por que a gente vai também abordar a questão de validação de token. Então aqui o nosso token começa como um valor NULL. E o nosso userDetails. E no caso, ele também vai estar NULL.

**[02:30]** Eu não vou dar um shape pra ele agora, isso aqui já é mais do que o suficiente. Eu vou aqui só ordenar de ordem crescente esses variáveis. E agora a gente vai começar. Eu vou dar um export, const outSlice, igual a createSlice. E aí dentro do nosso createSlice, a gente vai passar todos os parâmetros. O primeiro é o name, que vai ser out. Depois eu vou ter o initial state, e aí a gente vai ter os nossos reducers. Nossos reducers também vão ser super simples. A gente não vai precisar utilizar muita coisa customizada. Basicamente, as ações que eu quero é, um, setar a autenticação. Então vamos lá. A gente vai dar um setAuthenticated.

**[03:25]** E aí o nosso setAuthenticated vai receber um state, um action. E simplesmente ele vai assinar o nosso payload, para dizer se o nosso autenticated está de acordo. Então a variável aqui, pelo tipo do initial state, já sabe que é o booleano. Então basicamente, quando eu der um setAuthenticated, se o usuário está autenticado, eu vou passar um valor booleano, dizendo se é true ou false. E ele começa como false. Ou seja, o nosso usuário começa deslogado na nossa aplicação, do jeito que é para ser. E aí, a gente vai ter o mesmo para o loading. E aí o loading, exatamente da mesma forma. Ele vai simplesmente pegar o payload, e o token. Também, super simples. O token a gente vai utilizar em todas as outras requisições subsequentes.

**[04:11]** Então o nosso token aqui, olha só, ele está como nulo. Mas aí, dentro do nosso payload, ele vai... A gente podia até dizer, no caso, que ele é um string. Então a gente vai... Vou colocar aqui como string. E eu vou saber que ele vai receber um string. Perfeito. E, no caso, a gente vai ter o nosso userDetails. Também vindo do nosso querido payload. Onde a gente vai simplesmente fazer essas atribuições. Como a gente estivesse fazendo o nosso getSet aqui. E aí, logo em seguida, a gente vai fazer os nossos exports.

**[04:59]** Então eu vou dar um export aqui no const. E aí a gente vai exportar os nossos actions. Então a gente tem o setIsAuthenticated, login, token, userDetails. Igual o nosso userActions. E aí, logo em seguida, a gente cria um seletor também para definir se o nosso isAuthenticated. E o nosso loading. Então, dito isso, a gente acabou de criar aqui juntos o nosso slice. O próximo passo é vir aqui no nosso store e adicionar. No caso, já tinha adicionado aqui. Mas você pode vir aqui e criar um auth. E aí, a gente vai dar um auth.sliceModeReducer. E aí, com isso, a gente adicionou aqui nos nossos combineReducers o nosso slice de autenticação.

**[05:49]** Com isso, agora a gente já consegue interagir com o Redux dentro do nosso state com essas variáveis. Que elas ainda não estão conectadas, mas agora a gente já tem o nosso esqueleto aqui para prosseguir. Beleza? Então é isso, pessoal. Eu espero que você tenha curtido essa aula. Se você ficou com alguma dúvida, me manda aí nos comentários. Me adicione em todas as redes sociais. VitorMLK. É muito importante que você faça perguntas. É muito importante que você interaja. Quem segue sabe que eu estou sempre respondendo vocês nos comentários do Instagram, LinkedIn e tantas outras redes sociais. Me diz aí o que você está achando dessas aulas. E eu te vejo na próxima. Até mais.

---

← [Keycloak config](../m08-keycloak-auth/f332-m08-a02-keycloak-config.md) · [KeycloakProvider](../m08-keycloak-auth/f332-m08-a04-keycloakprovider.md) →
