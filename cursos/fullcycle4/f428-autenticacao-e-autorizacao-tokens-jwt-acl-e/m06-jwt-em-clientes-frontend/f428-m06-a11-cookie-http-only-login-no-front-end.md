---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 11
titulo: "Cookie http only - login no front-end"
duracao: "10:44"
status: transcrita
conteudo_id: 15741
video_id: "3efcd062-b23b-4316-bfe3-33a2f06e4f20"
temas: []
---

# Cookie http only - login no front-end

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Cookie http only - aceitando refresh token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a10-cookie-http-only-aceitando-refresh-token-via.md) · [Cookie http only - proteção das rotas e refresh token no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a12-cookie-http-only-protecao-das-rotas-e-refresh.md) →

## Transcrição

**[00:00]** Agora nós vamos para a parte do front-end aqui para fazer o login com o cookie. Então eu deixei a parte de local storage comentada, você vai poder desabilitar quando for necessário. Essa parte aqui de cima vai ser idêntica, estou capturando o e-mail e o password. A primeira mudança crucial é que esse client token base, a DHTTP, ele não vai servir para o nosso propósito de trabalhar com cookie, porque ele sempre passa de forma manual no authorization barrier, ou refresh token ou access token. E nós vamos passar agora de forma automática. Ah, mas não dava para trabalhar? Dava até se a gente quiser criar um serviço isofórmico, que trabalha tanto de forma manual quanto de cookie, dá. Mas aí seria uma melhoria bem específica.

**[00:48]** Vai ter uma opção também no FETO que eu vou precisar passar para poder lidar com esses CUCs, a gente vai vendo isso no meio do processo. Então, eu criei um novo serviço. Ele vai ter a mesma pegada do anterior, porém, no construtor ele recebe qual é a URL base e como eu não tenho acesso aos tokens, eu vou guardar apenas a expiração para poder lidar lá, ver se ele está expirado, fazer renovação, enfim. Aí o que eu tenho que ficar ligado aqui, vamos usar esse cara, vai ser o client hook http only, passando o base URL, não tem as outras duas informações, e aqui eu faço agora o import dele.

**[01:38]** Então, eu faço o meu login. Está vendo que o login é exatamente igual? Mas a questão é que daqui para baixo eu só vou ter os tokens na memória, aqui nessa variável. Poderia guardar ela aí em alguma variável global, tem essa questão de gerenciamento de estado em cada um desses SPAs, eu não quero entrar nesse contexto, mas tanto no local storage quanto aqui, seria interessante que eu guardasse as informações do usuário no local storage, porque principalmente nesse caso, se eu atualizo a minha página, faço ali um F5 como que eu vou pegar as informações do usuário? Elas vão ter que estar guardadas em algum lugar.

**[02:27]** Então isso aqui é trivial, não vou fazer. Mas o que eu tenho que armazenar aqui agora são esses dois valores, porque eu preciso saber a expiração dos tokens. Se eu fizer o refresh, eu preciso recuperar essa informação de algum lugar, não tenho mais acesso ao cookie. Então, localStorage.setItem, vou colocar com o mesmo nome. E aqui eu passo o HTTP, essa informação está como pública aqui nessa parte e é importante colocar um mais com aspas aqui porque no localStorage a gente só armazena string, depois repara mesma coisa para o freshtoken. Pronto. É só isso? Sim.

**[03:33]** Por enquanto não vou redirecionar para a barra protected. Maravilha. Aí até para poder evitar qualquer coisa, eu vou abrir com uma janela anônima, localhost na porta 5173, barra, login. Eu não vou ter nada aqui no local store, já não sei as coisas do próprio Vue ali por conta do devtools dele. E aqui a parte de cookie. Vamos fazer a nossa chamada e aqui aconteceu um erro. E é um erro de CORS. Quando eu estou querendo trabalhar com o envio desses cookies, e não é só por conta que é HTTP only, mas que é enviado direto e são dois domínios diferentes, aí o browser aqui já está adicionando a política de CORS para ter mais segurança. Ele está falando, olha, se você quer fazer esse envio aí do 5 desse endereço para esse, então você vai ter que fazer as mudanças lá no seu CORS, o servidor precisa saber que o servidor está autorizando. Então nós vamos chegar lá no app.ts, aqui na parte de cores, eu vou habilitar o credentials igual a true e o orange, que antes estava com um asterisco, ele vai exigir que eu tenha o endereço aqui batendo com o endereço que está rodando no browser.

**[04:58]** Vamos atualizar novamente. E agora eu vou fazer a chamada. Agora deu certo. não teve nenhum erro. Vamos ver primeiro aqui o options. Então aquele credentials igual a true reflete nesse allowCredentials que ele está habilitando. Olha, eu permito que você me envie credenciais aí do seu endere, que você é uma outra aplicação. Então, o browser está entendendo isso. E o orange agora, antes que vinha como asterisco, vem como endereço. Essa é a exigência. Quando tem isso aqui igual a true, eu tenho que passar o allow orange com um valor real. Não pode ser o asterisco. Então, fiz a chamada e está aqui os cookies. Os cookies foram armazenados a princípio, mas eles não vão ficar disponíveis, porque tem essa mensagem que está aqui do lado, não tem como mostrar ela aqui para vocês, mas o que o Google Chrome está falando é o seguinte, olha, você tem um same site none, que é o valor que está aqui, e o secure está como false. Lembra que eu falei justamente, tem isso aqui na docs também que eu tinha acrescentado?

**[06:15]** Isso aqui está justamente na docs. Requer que a flag secure esteja marcada no cookie quando ele é non. Então, nós vamos ter que mudar aqui, e obviamente poderia colocar como variável de ambiente, mas os nossos fins didáticos, vou colocar isso aqui como true, e a gente vai ver a diferença. Então tome cuidado na hora que você estiver fazendo o teste, você vê que o browser mostrou igual esse aqui é um warning, ele não conseguiu armazenar agora vamos fazer a nossa chamada novamente, a gente vai ver que aqui em cookies está tudo ok agora inclusive esses aqui são os que ele não criou e esse aqui é os que ele não criou e esse aqui o que ele criou.

**[07:05]** E aí vem agora da política do browser, porque apesar dele ser HTTP only, não consigo acessar aqui, né? Se eu tivesse com o Secure True rodando com o HTTPS, nem esse access token iria aparecer. Ele não deixa, nem se você desmarcar aqui, então é uma política que ele está adicionando, mas eu tenho que marcar a flag para poder de fato oficializar que eu não quero que ele seja acessível, mas como é um same site and on, ele vai permitir que se faça o envio novamente. Beleza, então já temos aqui as duas informações, no local storage também temos que ter os dois timestamps, as duas datas de expiração. Uma vez que eu fiz o login eu tenho que lembrar duas coisas que foram feitas nesses dois cookies. O nosso cookie de token de acesso vale um minuto e o de refresh token vale sete dias.

**[08:11]** Eu não usei o refresh token ainda, então ele não aparece aqui, se ele for usado ele é carregado para cá e vai aparecer barra refresh token, mas tem aquela política do que o browser quando está secure ele faz restrições, então o browser pode mostrar e o outro não. O meu cookie já expirou, então ele some. O browser não deixa ele aqui. Então tem que lembrar desse ponto. Mas vamos fazer aqui um novo login. E se eu atualizar, que provavelmente ele vai aparecer, e agora se eu fizer essa chamadinha aqui, com o credentials include, eu estou autenticado. Olha que bacana isso. Então eu vou ter somente o meu access token sendo enviado porque o path é bar.

**[09:03]** Mas o meu refresh token está escondidinho. Se eu fizer a minha chamada para barra RefreshToken, que tem validade de 7 dias, ele apareceu aqui. Agora o que deu? 404 ah, porque eu fiz a eu fiz errado, que é post aí pronto, deu certo também aí a gente vê que vai o access token e vai o refresh token isso aqui é muito legal, então aqui a gente vê que vai o access token e vai o refresh token. Isso aqui é muito legal. Então aqui a gente tem essa segurança de não acesso.

**[09:53]** Não significa que isso aqui vai resolver todos os nossos problemas. Isso que eu quero apontar aqui o tempo inteiro. Não estou dizendo que essa solução mágica que vai tornar a sua aplicação mais segura, isso é ingenuidade da gente pensar. Nós temos ataques que podem acontecer com isso aqui, tá? Mas já vimos como funciona esse processo de login, vimos que esses tokens estão acessíveis aqui, mas também eles estão acessíveis porque é localhost, se fosse HTTP com os domínios tudo certinhos, eles nem seriam mostrados, a gente só conseguiria acessar, tem browser que vai mostrar, tem outros que não, a gente acaba vendo pela própria chamada aqui que é melhor pra ver esses cookies, eu posso ver aqui que em document.cookie está vazio, eles não são acessíveis

---

← [Cookie http only - aceitando refresh token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a10-cookie-http-only-aceitando-refresh-token-via.md) · [Cookie http only - proteção das rotas e refresh token no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a12-cookie-http-only-protecao-das-rotas-e-refresh.md) →
