---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Hybrid Flow"
aula: 3
titulo: "Trocando code pelo access e refresh token"
duracao: "19:29"
status: transcrita
conteudo_id: 11025
video_id: "7c5bcb8e-47f1-4593-94bd-faa1d9d32b20"
temas: []
---

# Trocando code pelo access e refresh token

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Hybrid Flow](f328-m09-fluxo-de-auth-hybrid-flow.md)

← [Testando o endereço de login e o retorno do code](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a02-testando-o-endereco-de-login-e-o-retorno-do-code.md) · [Implementação do logout](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a04-implementacao-do-logout.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuando essa saga aqui no Kiklokin, na última aula, nós fizemos o teste ali da URL de redirecionamento para o login, utilizando o Hybrid Flow, e também vimos o retorno do code na URL de callback. Então, no final da última aula, nós estávamos refletindo aqui sobre o makeLogin, que está dentro do nosso contexto, que ele não vai mudar, porque quando eu chamo, eu chamo dessa função, recebo ali os tokens, chamo aqui o login e altero o state, que é o contexto da informação de autenticação que é propagada por todos os nossos componentes, uma vez que isso aqui mudou, muda todos os componentes, eles são renderizados novamente, mas aí eu já estou autenticado, isso vai fazer com que quando é redirecionado para o login, esse alpha aqui tem conteúdo, porque o conteúdo já foi colocado aqui.

**[01:00]** O conteúdo já foi colocado aqui. Então, o usuário é redirecionado para o admin, para a área interna, e já consegue fazer as manipulações. E é aqui que entra a questão do modo híbrido pegar o melhor dos mundos, apesar dessa primeira etapa ela ser insegura, mas eu posso fazer a chamada para poder trocar o authorization code pelos tokens, essa chamada pode demorar, ela pode não ser muito performática, ela pode demorar 20 segundos, o usuário continua fazendo todo o uso do sistema, até que é feito, aí sim a gente tem a tríade dos tokens, access token, edit token, refresh token, que vai permitir que a gente continue mantendo a nossa aplicação atualizada na questão da autenticação, porque no momento que esse access token não...

**[01:56]** tiver expirado, é só fazer a troca. Então, como o nosso intuito aqui é ter a visão de forma mais abstrata, que você possa implementar também no seu framework, front-end ou no seu front-end da maneira que você quiser, eu nem vou criar essa função do zero, vou copiar ela para cá, porque é o que a gente já fez lá no Node, é o que a gente já fez aqui também, nós vamos ter um exchange code for token, o passo, o código de autorização, então, vou fazer a chamada passando ali as informações no post para poder fazer a troca, o client ID, que é o full-cycle client, o grant type authorization code, o próprio code vai ser o code recebido, o redirect URI tem que ser o mesmo que eu usei lá no início da autenticação e o nonce também.

**[02:52]** Então, aqui o endereço da nossa chamada, o open ID connect barra token, passando todos os parâmetros com o formula URL encoded, então, nesse caso aqui, a gente vai receber um JSON e olha só o que eu estou fazendo, eu estou retornando aqui o fetch API, ele vai retornar uma promessa que eu quero permitir que quem use use ainda a promessa para poder lidar como ele quiser. Então, aqui eu já pego os valores convertidos para JSON e no final, eu faço a chamada do próprio login, porque é esse cara aqui que vai fazer o login acontecer.

**[03:45]** Então, o exchange token, ele vai ser chamado lá no nosso provider, depois de fazer os dados, a gente tem... aqui o retorno, antes aqui, eu vou colocar em utils.exchangecode for token, a gente vai passar o code. Então, o que vai mudar agora aqui na nossa assinatura é que nós vamos ter o code também recebido como parâmetro. Então, eu vou colocar ele aqui, aqui também a mesma coisa. Beleza, então, quando isso aqui acontecer, eu vou usar um den, poderia usar async await também, mas aqui a gente vai ter como retorno o próprio AuthData como tem no próprio login, que é o payload.

**[04:47]** Então, aqui eu tenho o AuthData, nós vamos simplesmente fazer a mesma coisa aqui de cima. Até o Copilot já identificou o que eu quero. A gente vai fazer uma nova atualização, mas isso aqui pode ser executado com um atraso muito grande, porque o usuário já vai estar autentificado. Beleza, outra coisa que a gente pode fazer também que nós precisamos mudar é em relação ao RefreshToken, porque agora o nosso RefreshToken vai fazer parte do processo, mas no processo inicial, não. Então, aqui eu vou passar o RefreshToken, que vai ser uma string, mas ele não é obrigatório, e o state também não vai ser.

**[05:42]** Por quê? Quando a gente fizer a chamada do Exchange aqui, eu não vou receber o state de volta. Então, ele não pode ser obrigatório. Estou adequando a função login para poder funcionar para os dois casos. Tá, e aqui o RefreshToken, estava errado, agora a gente vai acrescentar aqui o DecodedRefreshToken, só que eu só quero fazer a decodificação se, caso, existir o nosso parâmetro ali RefreshToken, porque se não existir, eu não posso fazer a codificação. Tá, aí nós vamos fazer uma nova atualização, e a gente vai fazer uma nova atualização, tá, aí nós vamos fazer a verificação aqui do nonce, que é, se tiver RefreshToken, e se o nonce do nosso RefreshToken decodificado for diferente do nonce que está ali no cookie, então, invalid nonce também.

**[06:56]** Aqui ele vai chiar. Na verdade, eu não preciso fazer dessa forma, né, se eu ver que o DecodedRefreshToken existe, já é a lógica para poder garantir essa verificação, porque se ele for null, significa que o RefreshToken não foi passado, beleza. Então, por último, a gente analisa aqui se tem DecodedRefreshToken para poder fazer a inserção do RefreshToken nos cookies. E no caso do logout, só para não esquecer, porque senão esse detalhezinho aqui a gente já pode fazer agora, eu vou remover também o RefreshToken ali dos cookies.

**[07:44]** Ou de bola, será que eu quebrei aqui alguma coisa de tipo? Não, porque o login, ele agora tem que tomar cuidado aqui. Aqui vai ser um null, porque o terceiro parâmetro é o refresh, o terceiro que é o refresh e o último que é o state. Então, poderia fazer aqui um SM, quero me preocupar com o tratamento disso aqui. Aí ele vai mostrar esse link, isso aí é questão depois de fazer ajustes, só para o TypeScript não chear aqui com a gente.

**[08:31]** Poderia também colocar um ExpectError, né? Acho que vai ser melhor que o n aqui. Para o RefreshToken. Tá, aí aqui foi passado. O outro lugar também que é utilizado o login é no Exchange aqui embaixo. Então, a gente está passando o AccessToken, o EditToken, o RefreshToken e o State não, beleza. O processo é esse, pessoal. Atualizou aqui tudo bonitinho, não deu nenhum problema. Então, agora vamos ver todo esse processo acontecer do Hybrid Flow. O que a gente vai fazer aqui agora?

**[09:17]** Vamos... Eu estou clicando aqui, esqueço de clicar nesse botão aqui do lado que já vai fazer o processo. Então, vamos lá. Login. E ele deu um InvalidState. Provavelmente eu devo ter passado... Ele deu em qual linha? Ele deu aqui, né? Eu tenho que fazer outra verificação, na verdade, que o State não está aqui. Então, eu tenho que fazer outra verificação. Verificação, na verdade, que o State não é obrigatório.

**[10:04]** Então, eu tenho que olhar somente se eu tiver o State. Porque se eu não tiver o State... E State e... Se for diferente, beleza. Então, vamos limpar tudo aqui. Fazer um barra login. Agora sim, olha. Somente a chamada parece que deu errado. Ele deu um 401. O InvalidClient...

**[10:55]** Será que eu passei o Client errado? FullCycleClient... O Realm está errado. Beleza. Vamos voltar para cá. Limpando, fazendo login. Eu acho que ainda deu algum erro. Deixa eu limpar tudo aqui. Ele está preservando logs. Vamos ver aqui a nossa chamada. Ele deu o erro 400. Diria o outro para o modq.

**[11:42]** Vamos ver se a gente está passando aqui alguma informação correta. FullCycle Realm... Está aqui o código. Esse código está errado. A gente esqueceu de fazer uma coisa lá no callback. Porque aqui no callback, nós vamos precisar também do code. Então, SearchParam. GetCodeAsString. Aí, qual é a ordem aqui? Ele é o terceiro parâmetro. Então, para o terceiro parâmetro, a ordem aqui, ele é o terceiro parâmetro. Então, passo o code aqui. Show de bola. Então, limpando... O cookie, vamos ver agora.

**[12:32]** Na verdade, eu tenho que limpar tudo. Os cookies. Aqui ele limpou tudo bonitinho, beleza. Vamos fazer aqui um barra. Login, e ele deu um erro de cores. Erro de cores. Será que eu fiz alguma mudança aqui no meu cliente? Não tinha percebido? Vamos ver aqui. Vamos entrar aqui com o Admin. OocycleHelmi. OocycleClient.

**[13:21]** Aqui a gente está permitindo qualquer endereço. Como aqui tem essa... barrinha... Eu estou postando sempre que o endereço aceito é localhost na pasta 3000 barra. Colocando aqui somente o asterisco, então, eu não tenho essa exigência mais. Vou salvar. Agora vamos fazer o teste de novo aqui. Eu acredito que seja isso. Eu tenho que limpar o console, limpar o network, cookies tudo limpo. Ele ainda deu problema de...

**[14:12]** invalid token. Eu fiz um debug mais específico para ver por que era aquele invalid token, achando que era o refresh token que estava não sendo passado corretamente, mas naquela troca do authorization code pelo access token, não vai vir o ID token. Ele já está presente na nossa mão. Então, nós temos que... Porque a gente já está autenticado, ele não vai ser gerado novamente. Então, nós temos que tomar o cuidado aqui que o ID token pode ser uma string, como ele pode ser nulo. Então, ele também tem que ficar aqui no if. Na decodificação é aqui que estava acontecendo o erro, que ele estava passando nulo quando esse login estava sendo chamado.

**[15:00]** Aqui nós não temos ID token, então, estou passando aqui como nulo esse parâmetro. Lá embaixo, também, no armazenamento, eu só vou armazenar se eu tiver. Beleza. Então, vamos testar aqui o processo novamente. Application. Aí, eu vou fazer um barra login. Na verdade, vamos ver aqui o procedimento contrário. Vamos falar assim, o restante a gente já está careca de saber. Aí, ele deu que o code é inválido. Vamos tentar fazer aqui a geração novamente.

**[15:46]** Como eu estava com essa tela aberta aqui, limpando tudo. Beleza. Então, aqui no network, nós temos a troca feita, a resposta, o access token e o refresh token. Eles têm que estar armazenados aqui. Então, o refresh token está aqui. Serve para a gente poder fazer a atualização. Vamos até fazer a comparação aqui do... Principalmente o refresh token com o nonce, que é aquele 0.4 ali, que foi gerado. Aqui, 0.4.

**[16:35]** Então, o nonce dá a mesma forma. Beleza. Então, aqui está o nosso fluxo de autenticação, com todos os três tokens. No caso aqui agora, se a gente quisesse até fazer uma melhoria, o state, o nonce, já poderiam ser removidos aqui nesse estágio. Então, nós temos justamente esse cenário. Imagine que a gente tivesse, por exemplo, Imagine que... Porque isso aqui acontece muito rápido. Essa chamada aqui acontece bem rápida. Mas, sim, tem ambientes que são limitados. E essa chamada aqui, ela pode demorar. Então, na verdade, a gente até conseguiria fazer um teste, como diria o outro, mais ou menos aqui, colocando um throttling na rede, um slow 3G, daria para a gente poder fazer um slow 3G.

**[17:30]** Vai ser bem lento para poder fazer, inclusive, um redirecionamento. Mas quando voltar para cá, eu já tenho esse token, já posso fazer as coisas que eu preciso ali enquanto a minha troca acontece. E nesse cenário aqui, nós podemos trabalhar da seguinte forma. Isso serve também para o implicit flow. Mas nesse aqui vai caber bem mais, porque eu tenho um fresh token. Nós podemos fazer a configuração no painel do Key Cloaking, aqui no Realm Settings, que pode ser diretamente no client, também dá para poder fazer essa configuração, mas de tokens aqui, nós temos o tempo de validade do token, que nesse caso nosso aqui está cinco minutos.

**[18:21]** Eu não lembro se eu mudei isso aqui. Mas eu poderia colocar tokens com baixa duração. Então, aquele primeiro token que veio do retorno do access token, ele iria expirar muito rapidamente e não tem-se o refresh token. Então, se alguém capturar aquilo ali, ele vai ficar a ver navios. O tempo de duração daquilo é muito pouco. E depois a gente acaba renovando. Então, esses insights são importantes. Quanto mais exposto você estiver com a sua autenticação, manter tokens com um tempo de duração melhor pode ser necessário. Mas, às vezes também, você tem esse cenário de rede limitado, manter um token de curta duração não vai ser legal, porque vai forçar você a fazer chamadas de rede para renovar.

**[19:10]** Então, não adianta. Então, você tem que entender também o contexto todo. Mas a questão é, quanto menor for o tempo de duração de tokens, mais seguro vai ser a nossa comunicação. Então, pessoal, vamos seguir na nossa saga. Na próxima aula, a gente só vê o logout funcionando, porque não mudou nada. É isso aí e até a próxima.

---

← [Testando o endereço de login e o retorno do code](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a02-testando-o-endereco-de-login-e-o-retorno-do-code.md) · [Implementação do logout](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a04-implementacao-do-logout.md) →
