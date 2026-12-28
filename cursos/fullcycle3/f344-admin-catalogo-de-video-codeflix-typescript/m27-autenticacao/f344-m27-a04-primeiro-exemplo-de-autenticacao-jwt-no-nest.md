---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 4
titulo: "Primeiro exemplo de autenticação JWT no Nest"
duracao: "19:18"
status: transcrita
conteudo_id: 12208
video_id: "c922aa6c-4b17-4c13-a0c2-90b7dbbe8d5b"
temas: []
---

# Primeiro exemplo de autenticação JWT no Nest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Entendendo como vamos usar o token JWT no Nest](../m27-autenticacao/f344-m27-a03-entendendo-como-vamos-usar-o-token-jwt-no-nest.md) · [Usando chave pública do Keycloak no Nest](../m27-autenticacao/f344-m27-a05-usando-chave-publica-do-keycloak-no-nest.md) →

## Transcrição

**[00:00]** Qual das belezas, continua a nossa saga aqui no nosso CodeFix, a gente vem do catálogo. Agora, nós vamos trabalhar aqui, habilitando o suporte, a autenticação JWT no Nest. O Nest, inclusive, tem um pacote dele que já organiza tudo para a gente. É bem simples de trabalhar e depois a gente vai vir aí com a ideia da certificado público, de autorização das coisas que nós precisamos. Então, bora aqui para o VS Code. A primeira coisa que a gente tem que fazer é instalar o arroba nestjs-jwt, que é o pacote que vai dar suporte ali. Então, já deixo ele instalado aí. E nós podemos criar um módulo que vai servir para que a gente possa fazer a nossa parte de autenticação.

**[00:49]** Então, eu já vou gerar um módulo de alphi. A gente vai conversar depois sobre boas práticas. Nós estamos trabalhando com o Domain Drain Design e outras coisas também. Então, vamos mover esse alphi para cá. Aquela é uma história que a gente está fazendo. Nós vamos ter aqui um alphimódulo. Aí vamos ver só aqui no appmod se ele não... Ele colocou errado. Então, vamos importar aqui corretamente. E esse alphimódulo pode ficar lá para cima. Ele pode ficar aqui depois do ReptMQ. Deixar sempre os módulos de funcionalidades por último. Beleza.

**[01:35]** Agora, o que a gente vai fazer? Aqui, uma vez instalado, vamos gerar um serviço. Só para a gente poder ver como funciona essa questão do JWT, eu vou exportar aqui uma classe que eu vou chamar de alphiservice. Vamos supor que a gente estivesse validando o usuário e senha da nossa base de dados. Então, eu teria um login aqui, recebendo e-mail e password. Então, eu teria alguma lógica para buscar o usuário no banco de dados. Depois que eu o recuperei pelo e-mail, no banco de dados pelo e-mail, verificar as senhas.

**[02:32]** Enfim, me interessa como eu estou trabalhando com a senha, armazenando ela no banco de dados. Recebi aqui a senha e a gente vai fazer a verificação. Esse é o princípio. Independente do que você estiver fazendo, se a sessão eCooking fez essa verificação. Aí, nós vamos gerar aqui esse login JWT. Então, como nós temos lá a nossa lib, vai ter um serviço chamado de JWT. Vou chamar de JWTService, que a gente importa lá da lib. E aqui, a gente acaba fazendo a geração do payload que a gente quer que fique ali naquele segundo espaço do JWT.

**[03:20]** Vamos pular aqui, eu queira que seja acrescentado o e-mail. Vou acrescentar informações sensíveis. Poderia colocar lá o nome do usuário. E outras informações relevantes. Permissões também e tudo mais. Aí, aqui eu posso retornar. Eu poderia retornar o token direto ou poderia colocar dessa forma, o token de acesso. Então, eu passo aqui o método sign com objeto, ele vai me devolver uma string e a gente está devolvendo aqui esse resultado. Então, esse serviço ficaria aqui.

**[04:11]** E agora nós temos que configurar o módulo do JWT aqui. Ou melhor, ele ficaria em providers. Então, deixa eu colocar providers aqui, aí vem imports, aí utilizo o JWT-module.reditor. E aí, a gente vai colocar aqui se a configuração dele, por exemplo, vai ser global, que aí o serviço de autenticação poderia ser acessível em outros lugares. Aí, por enquanto aqui não tem essa necessidade. Qual seria a chave criptográfica? E aqui que está a chave da questão, porque nós vamos passar um certificado público, mas por enquanto aqui vai ser uma chave que eu posso colocar um 23456, pode ser qualquer coisa.

**[05:07]** Se você estiver usando esse tipo de chave única, que seja algo muito grande, com muitos caracteres, porque se alguém adivinhar a sua chave, você está com a sua aplicação totalmente aberta. E aqui eu posso passar também informações de como que ele vai verificar. Ele vai tanto gerar o token, como que ele vai gerar o token, e na hora que ele vai fazer a verificação, por exemplo, tem um spy in aqui, que eu posso colocar que o token vale 60 segundos. Então, show de bola.

**[05:56]** É só isso que a gente precisa. E claro que isso aqui poderia... Eu tenho um REST 35, eu posso pegar isso aqui de uma variável de ambiente. Então, nós já temos o modo na nossa aplicação, vamos criar aqui pelo menos um controller. Para que a gente possa brincar e entender essa questão. Então, aqui um alphi controller. Um controller aqui em cima. A gente pode colocar uma rota de alphi. Esse aqui é só para que a gente possa brincar. Aí eu vou ter aqui um POST. Login, em que eu recebo um BORI.

**[06:46]** E aí, eu pego aqui o meu serviço de autoindicação. E aqui nós retornamos, eu posso retornar direto a chamada do login, passo aqui o e-mail e o password do BORI, e já está de bom trabalho. Vamos registrar aqui, então. Tenho a parte de controllers, alphi controller, certo? Maravilha. Então, agora vamos rodar aqui a nossa aplicação. E eu posso fazer a minha chamadinha. Vou fazer aqui um POST. HTTP, dois pontos, barra, barra, localhost na porta 3000, barra, alphi.

**[07:38]** E aqui a gente vai enviar um application JSON, que a gente vai ter o e-mail. Como a gente não está fazendo nada, ela pode ser qualquer coisa. Vamos colocar admin, user, arroba... admin, arroba, user.com, e o password. 1, 2, 3, 4, 5, 6. Eu tinha esquecido de fazer uma coisa aqui no serviço, porque quando eu fui fazer um teste, ele estava mostrando que o serviço do JWT era undefined, ele tem que ter um injectable aqui, para ele ser injetável.

**[08:25]** Então, agora vamos fazer aqui uma requisição, e está lá o nosso token JWT, um token bem menor que o do Keycloak, principalmente porque o payload nosso é pequeno, mas olha só a diferença do algoritmo criptográfico. Nós temos o HS256, não é o que está usando a chave assimétrica. Então, aqui é o payload, está o nome e o e-mail, e ele coloca pelo menos duas informações ali. Ele foi criado aqui nesse timestamp, e a data de expiração são 60 segundos. Então, a minha chave aqui é 1, 2, 3, 4, 5, 6. Está vendo que ele conseguiu verificar a assinatura do token? Beleza. Então, vamos criar agora.

**[09:11]** A gente consegue emitir tokens. Como que eu posso fazer para poder proteger as minhas rotas? Então, nós vamos gerar um guardião. Um guardião, ele vai ser... Inclusive, esse conceito é puxado lá do Angular. Ele vai ser um serviço que vai receber um contexto de execução, que eu posso autenticar alguma coisa vindo do RaptMQ, Apache Kafka, qualquer coisa. Eu vou receber esse contexto e fazer uma validação se eu o autorizo a executar aquele contexto. Então, esse guardião vai executar antes do controller ou de um consumidor que você tenha. Então, a gente pode gerar esse cara aqui, o guard.

**[09:57]** Eu vou chamar ele de alph também, tudo é alph. Então, eu jogo ele para cá. Aí, eu não quero nem trabalhar com esse teste aqui. Então... Tira essa pastinha. Está vendo que até tem um símbolo do Angular ali, segundo esse tema que eu estou utilizando. Deixa eu ver se ele jogou esse alph em algum lugar. Não. É importante ver se ele não registrou. Então, primeira coisa, ele vai ser um... Na verdade, nem todo guardião depende de algum outro serviço. Então, eu poderia passar ele direto onde eu quero usar.

**[10:45]** Mas como ele vai depender do serviço de autenticação, então, eu tenho que registrar ele como um serviço também. Está aqui o nosso guardião. Então, é uma classe que tem um injectable, ele implementa esse canActivate, que exige que seja implementado o método canActivate, que recebe o contexto da execução. Aqui, a gente já aprendeu o contexto. Pode ser HTTP, pode ser RAPTMQ, pode ser qualquer outra coisa. E aí, eu tenho que devolver aqui ou um throwFalse, ou uma promessa que devolve um throwFalse, ou um observable do ReactVX que devolve um throwFalse. Então, ele vai saber se ele vai trabalhar... Se ele vai poder ativar a execução do contexto através do valor booleano.

**[11:36]** Então, a gente pode pegar aqui a requisição, pegando o contexto, e convertendo ele para HTTP, getRequest. Vamos supor que a gente enviasse aqui... Eu quero proteger... Vou criar uma rota protegida. Protected. Então, eu só posso acessar essa rota aqui, se eu tiver protegido. Vamos criar aqui um get. Get. Então... A gente acaba fazendo aqui...

**[12:21]** Eu coloquei um prefixo na rota, alph ali. Então, aqui seria barra... Não é só fazer um get, que eu tenho um barra... Não é barra protected, é porque eu coloquei o método como protected. Um é get, outro é post, então, posso acessar aqui da mesma forma. Então, aqui eu passaria um authorization com um tipo... Isso aqui é apenas um escopo, que é o bearer, passando aqui o token JWT. Então, aqui no meu guardião, a ideia é justamente que eu capture a minha request e agora eu quero extrair o meu token daqui. Então, eu poderia pegar a minha request... Aqui seria até interessante que a gente colocasse o tipo dessa request, que é o tipo request lá do Express, porque por debaixo dos canos é Express.

**[13:14]** Então, eu tenho aqui headers... E eu posso pegar o authorization. E aí, do authorization, nós vamos tentar fazer um split, porque aqui eu vou ter um bearer. Mais o meu token. Então, se eu fizer um split com um vazio... E pegar a posição 1, eu estaria pegando o meu token. E aí eu verifico, por exemplo, não tem o meu token... Posso retornar aqui, fazer um throw new... Unauthorized exception, que vai retornar um 401, por exemplo.

**[14:05]** Tá? Então, vamos fazer aqui o seguinte. Eu vou chegar... no meu controller e eu coloco assim, use guards, passando um new auth guard. Por enquanto, ele não tem dependência nenhuma, eu posso instanciar ele dessa forma. Agora, vamos rodar aqui a nossa API. Está aí, ao rodar aqui, se eu não enviar nada, vamos ver o que vai acontecer. Está vendo 401. Certo? Então, eu não consegui capturar nada ali. Aí, depois, se eu tenho o meu token, eu vou tentar fazer a verificação ali, se ele é válido, e também verificar...

**[14:53]** Posso verificar várias coisas, mas aí a gente vai precisar do serviço do JWT. Então, JWTService, é do tipo JWTService. Aí, para poder fazer essa verificação, eu faço this JWTService, verify. Dá para usar o verify... Não precisa nem ser o async, porque ele tem um async também. Eu passo aqui o meu token... E passo qual é o meu secret, que é 1, 2, 3, 4, 5, 6, que é a minha chave que está definida... aqui no meu módulo de autenticação.

**[15:44]** Isso aqui, às vezes, pode retornar, dependendo do formato do token, posso ter um token, mas alguém passou alguma coisa totalmente absurda, eu posso ter um erro. Então, a gente acaba retornando esse unauthorized aqui de qualquer maneira. Então, isso aqui acaba retornando para a gente o payload. Pega aquela segunda parte do token que já está codificada, e eu poderia colocar ali na minha request, numa posição user, que ficaria disponível para que eu possa acessar lá no controller. Então, no final das contas aqui, eu retorno um true. Se ele acabar caindo no catch, ele vai instaurar um erro.

**[16:33]** Maravilha. Então, vamos rodar aqui novamente. Não tenho nada, então, peguei aqui o meu token. Agora, authorization, bearer, passando o meu token. E agora, eu posso pegar o meu token, e ainda eu estou desautorizado. Deixa eu ver se eu não cometi nenhuma gafe aqui. E claro, agora, como ele precisa do JWTCS, é aquela mesma situação lá do filter. Eu tenho que registrar, ele já está registrado aqui, na verdade, e no controller, eu tenho que chamar ele como apenas uma classe.

**[17:19]** Como o token dura 60 segundos, vamos gerar aqui um novo. Ele acabou retornando... Ele deu certo, é por causa do nosso oper, eu não posso retornar um texto dessa forma, tem que ser pelo menos um... Colocar um name, ok. Vamos fazer a chamada novamente, está aí. Se eu não passar um token válido, ele vai retornar o 401. Então, isso aqui é a essência da autenticação JWT com o NEST. Eu tenho o guardião, que faz a verificação.

**[18:06]** Ele pode ser usado diretamente em cima de uma ação do controller, pode ser usado até lá no REPT-MQ, que não faria sentido nenhum. E também eu posso usar ele de forma global, se eu quiser. Mas de forma global, não sei se você tem todas as rotas da sua aplicação, que... Tudo de forma global, não sei se você tem todas as rotas da sua aplicação, que tudo da sua API tem que estar autenticado, isso é muito pouco provável. Então, é melhor que a gente use em cima do próprio controller. Se eu usar o UseGuard, aqui todas as rotas seriam exigidas a autenticação. Mas aqui não seria legal, porque o login é aberto.

**[18:53]** Mas, por exemplo, se eu estivesse lá em um controller de categoria, eu poderia colocar aqui, e vai ser assim que a gente vai fazer para gerar essa autenticação aí. Mas a primeira questão é ter o nosso modo de autenticação configurado, ver como que funciona, para a gente poder dar prosseguimento. Então, pessoal, vamos seguir a nossa saga, é isso aí, e até a próxima.

---

← [Entendendo como vamos usar o token JWT no Nest](../m27-autenticacao/f344-m27-a03-entendendo-como-vamos-usar-o-token-jwt-no-nest.md) · [Usando chave pública do Keycloak no Nest](../m27-autenticacao/f344-m27-a05-usando-chave-publica-do-keycloak-no-nest.md) →
