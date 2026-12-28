---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 4
titulo: "Criando redirecionamento para o login do Keycloak"
duracao: "14:16"
status: transcrita
conteudo_id: 11011
video_id: "258f907e-e0d8-4bd1-880f-82b9a25ae079"
temas: []
---

# Criando redirecionamento para o login do Keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Criando páginas necessárias para a autenticação](../m08-fluxo-de-auth-implicit-flow/f328-m08-a03-criando-paginas-necessarias-para-a-autenticacao.md) · [Testando autenticação e retorno do callback](../m08-fluxo-de-auth-implicit-flow/f328-m08-a05-testando-autenticacao-e-retorno-do-callback.md) →

## Transcrição

**[00:00]** Salve, das belezas. Continuamos essa saga aqui no Key Cloaking. Agora, nós vamos fazer a primeira etapa do fluxo de autenticação em Blizzard Flow, que é o momento de acessar a aplicação React e redirecionar para o Key Cloaking. Ou seja, nós vamos ter que gerar o login, ou melhor, gerar a URL do login, como foi feito lá com o Express. A gente já viu como que isso é simples de fazer com o próprio URL Search Patterns. Então, eu acabei já colocando aqui um código nesse arquivo utils.ts. Esse arquivo aqui vai servir como base para poder criar toda a base de autenticação. Eu quero fazer nesse arquivo as configurações mais de baixo nível em relação à autenticação aqui do nosso front.

**[00:51]** Esse arquivo poderia ser utilizado lá junto com o Angular, junto com o Vue.js. Aqui dentro desse arquivo, nós não vamos ter nada de React. Então, se você pegar e usar esse exemplo aí no seu SPA favorito, tudo bem, para mostrar que depende de qualquer lugar que a gente queira trabalhar. Beleza, vamos entender a lógica desse arquivo aqui antes de implementar aqui na nossa página de login. Então, a ideia é chamar essa função, retornar o endereço de login. Eu não estou preocupado aqui em fazer o redirecionamento. Isso aí é com o próprio componente. Já quero trabalhar também com o State Pattern e com o nonce para já adicionar essa proteção que foi vista no capítulo anterior ali sobre a taxa.

**[01:45]** Então, como eu já falei que você pode utilizar eu já falei que você gera um número aleatório conforme você quiser, não tem uma regra específica. No caso aqui do front, como a gente não tem acesso ao cripto do Node.js, temos acesso apenas ao JavaScript que está ali no browser, usei o próprio MathHandle aqui para ele poder gerar um número aleatório para o State. Na verdade, ele vai gerar aqui uma sequência de caracteres para o nonce para o State. E aí o mesmo sistema, apesar da gente ter front-end, é o mesmo sistema. A gente armazena essas informações locais e por questão de segurança, para ser mais seguro, se armazena no próprio cookie.

**[02:33]** Então, eu estou utilizando esse js-cookie, pode ser utilizado qualquer lib para poder armazenar nos cookies e, claro, lembrar de, em produção, armazenar em cookie. Seguro, com HTTPS, para impedir que outros tenham acesso a esse cookie. Então, armazenamos lá o nonce, armazenamos o State, criamos os parâmetros que são adicionados como carry string ali na nossa URL. Show de bola! Então, esse código aqui faz isso. Agora, no login, como que vai ser a nossa lógica aqui para poder fazer o redirecionamento? Vamos imaginar o seguinte. Estou acessando o meu barra-login.

**[03:21]** Pode ser que eu já estou autenticado. Eu não precisaria redirecionar lá para o cookie. Isso é uma verificação importante. Daqui a pouco, a gente vai montar aqui um context API, que é um gerenciamento de estado aqui dentro da própria aplicação React, que essa informação é trafegável, acessível em todos os componentes. Então, imagina que a gente tem aqui alguma coisa que é o contexto da autenticação. Então, eu tenho aqui um alph... Qual é o texto? Vai ser um objeto. E aí, eu tenho aqui... Se tem um alph lá...

**[04:08]** Posso colocar aqui se eu estou autenticado ou não. Se alph é uma informação booleana. Esse carinha aqui não vai ficar dessa forma. Quando a gente terminar, ele vai puxar as informações necessárias para saber ali pelo cookie se a gente está autenticado ou não. Mas, por enquanto, ele vai ficar fixo. Mas imagine que isso aqui seja true. Então, aqui no retorno do nosso componente, a gente vai fazer aqui a seguinte análise. Se alph é true... Então, eu quero navegar para o meu admin. Então, eu vou usar aqui o componente navigate desse React Router.

**[04:53]** Posso colocar aqui a rota... Barra admin. Caso contrário, eu quero mostrar um carregando. Um loading. Justamente porque em um componente React a gente tem que retornar alguma coisa. Então, vamos pegar aqui no roteamento... Eu vou duplicar... Na verdade, aqui eu posso tirar esse private route e deixar somente o admin dessa forma. Então, a primeira coisa que eu estou verificando aqui... Eu vou redirecionar para o admin e mostro um loading.

**[05:42]** Para poder retornar. Aí eu utilizo o useEffect. Que lida com os efeitos de renderização do componente, porque isso aqui é chamado várias vezes por um React adequar ao comportamento de acordo com o que o usuário vai mexendo. E a gente acaba... Olhando aqui o... Nosso contexto. Se eu tiver... Um alphi... Melhor, se eu não tiver alphi indicado, então eu faço um window.location.href... Passando o nosso makeUrlLogin.

**[06:34]** A gente não pode retornar isso aqui direto. Poderia até colocar um if aqui, mas não é uma boa prática quebrar o comportamento aqui. É bom colocar no efeito. Inclusive, ele está espiando aqui comigo. Falou, coloca isso aí no use mesmo, porque vai ficar recriando. São coisas do próprio React. Mas a questão é que quando ele vir aqui na primeira renderização, vai ter um loading, que você poderia colocar um CSS ou qualquer coisa nesse sentido. Enquanto ele vai aplicar aqui o redirecionamento e de fato vai lá para o que colocou. Caso você esteja autenticado, a gente pode até fazer aqui o teste. Estou com o byte rodando? Não. Então... Vamos ver aqui.

**[07:25]** Barra login. Ele mostrou ali a admin, então a gente vai ver aqui no DevTools. Olha. Vai acontecer. Eu acessei o barra login, depois ele vai redirecionar para o barra admin. Claro que eu não tenho isso prescrito aqui, porque é uma SPA. Mas o que eu queria mostrar aqui para vocês é a ideia. Então, eu vou colocar aqui como false. Isso vai fazer com que a gente faça o redirecionamento. Então, agora, quando acessar o barra login, então, olha só, nós temos aqui um client not found. Vamos olhar se eu fiz alguma coisa específica ali, se eu quebrei meu client, etc, mas tivemos o redirecionamento.

**[08:15]** Então, acessei o barra login, ele formou o endereço e fez o redirecionamento aqui. Com todas as informações pertinentes. Está aqui o nosso nonce e o state. Aqui é o hash. Está sendo armazenado lá nos cookies. Local host na porta 3.000. Agora, vamos ver aqui por que que... Na verdade, eu sei por que. Eu tenho a aplicação aqui de... Acho que é diferente, né? Eu tenho o Helm e o client, na verdade, é o nosso full-cycle client aqui. Full-cycle client.

**[09:05]** E aqui, na verdade, é o full-cycle Helm. Então, vamos lá de novo. Local host na porta 3.000. Login. Deixa eu limpar aqui, porque eu estou preservando o log. E pronto. Ele deu... Um erro aqui, que é comum. Vamos pegar aqui o retorno de volta. Apesar que eu acho que eu... Apesar que eu vou conseguir pegar esse retorno aqui. Tem o callback.

**[09:50]** Que é o carregamento dos componentes. Está aqui o callback. A gente não consegue nem ter acesso aqui, mas vamos pegar essa URL para ver o erro que está acontecendo. Então, a gente tem ali o endereço. Aí ele mostrou um erro e na descrição ele está falando que o cliente não é permitido para iniciar o fluxo do implicitization. Para iniciar o fluxo do implicit flow. Ele está desabilitado. A gente tem que habilitar ele lá no admin. Então, vamos... Acessar lá o admin. Para a gente poder trabalhar com esse fluxo aqui.

**[10:37]** Na verdade, tem que ser o Realm Master. Client, full-cycle client. Aqui embaixo já vai ter a informação. A gente poder habilitar o implicit flow. Beleza. Então, agora vamos ver que ele redirecionou de volta. Para o callback como a gente colocou. Então, barra login. Deixa eu tirar essa... Claro, porque também eu destruí a aplicação ao fazer essa adição aqui. Agora já deu certo. Então, vamos olhar aqui novamente. Barra login.

**[11:23]** Então, acessamos aqui. Inclusive, tem lá os cooks. E aqui está o redirecionamento. Ele está esperando... Que a gente informe ali a nossa senha. Agora, um detalhe importante sobre o implicit flow. Agora vamos consolidar aqui a questão na aula. É que o response type que na authorization code era code. Aqui eu coloco token. E aqui é um ponto importante sobre isso. Se você colocar apenas token, vai retornar apenas o access token. Na hora que vier de volta com o callback.

**[12:13]** Então, se você quer o ID token também, você coloca o ID token. Então, aqui está o ponto de você ver... Não, espera aí. Já tem tudo no access token. Não preciso colocar ID token. Mas eu estou colocando ele aqui apenas por conveniência. E aqui eu vou colocar o ID token. E aqui eu estou colocando o escopo OpenID. A nossa autenticação também. Eu acho que o escopo em OpenID não é necessário. A gente deixa comentado aqui depois no teste. Se for necessário, a gente habilita novamente. Porque como já está o OpenID aqui, ele vai retornar os dois tokens. Então, se você tivesse aí uma aplicação HTML comum.

**[13:02]** Num Vue.js, no Angular é o processo de você levantar a autenticação com a sua lib. Verificar se está autenticado e redirecionar para o admin. Caso contrário, talvez você não precisa de um loading. Dá para fazer sem aqui, mas isso aqui é conveniente. Porque é o primeiro acesso que o usuário está dando ao nosso sistema. Mostra algum carregamento, mostra acessando tal. Ele redireciona lá para o QCloak. Mas o que está fazendo aqui é essa análise. Toda vez que o alph.context mudar. Que é o nosso objeto depois que a gente vai trabalhar com esse contexto. Vai executar novamente o useEffect. Então, carregou a princípio.

**[13:49]** Aqui ele está com o alph igual a falso. A gente vai fazer a leitura inicial do QCloak. Na primeira renderização do componente login. Nós já vamos saber se a gente está autenticado ou não. Então, é aqui que a gente faz o redirecionamento. Para sempre retornar alguma coisa aqui com o React. Show de bola pessoal. Então, fizemos aqui a nossa primeira etapa. Vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando páginas necessárias para a autenticação](../m08-fluxo-de-auth-implicit-flow/f328-m08-a03-criando-paginas-necessarias-para-a-autenticacao.md) · [Testando autenticação e retorno do callback](../m08-fluxo-de-auth-implicit-flow/f328-m08-a05-testando-autenticacao-e-retorno-do-callback.md) →
