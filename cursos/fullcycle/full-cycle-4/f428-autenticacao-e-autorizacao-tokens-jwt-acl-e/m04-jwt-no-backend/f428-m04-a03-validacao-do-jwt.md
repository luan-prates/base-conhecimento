---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 3
titulo: "Validação do JWT"
duracao: "11:18"
status: transcrita
conteudo_id: 15656
video_id: "d3820742-3e16-48ae-89fb-f7af416f2ba6"
temas: []
---

# Validação do JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Geração de tokens JWT](../m04-jwt-no-backend/f428-m04-a02-geracao-de-tokens-jwt.md) · [Separação do login e melhorias no tratamento de erros](../m04-jwt-no-backend/f428-m04-a04-separacao-do-login-e-melhorias-no-tratamento-de.md) →

## Transcrição

**[00:00]** Agora que nós conseguimos gerar token e JWT a partir das credenciais de usuário, inclusive até a gente não testou na última aula, mas ele vai dar um erro aqui de credentials, de invalid credentials, que a gente pode tratar depois, e quando acontecer esse erro, inclusive, vai crachar aqui o servidor, porque eu não fiz o tratamento, só você fazer um Ctrl C. aqui o servidor, porque eu não fiz o tratamento, só você fazer um CTRL C. Agora eu quero proteger as minhas rotas de usuário e usar esse token para provar que eu estou apto, estou autenticado para que eu possa consumir essas informações. Então o nosso objetivo uma vez que eu tenha esse token JWT, é passar esse token em todas as requisições para que eu tenha esse token JWT, é passar esse token em todas as requisições, para que eu possa estar autorizado, na verdade, às vezes a gente fala, troca o conceito, mas que eu possa estar apto a manipular os usuários.

**[00:56]** Então, utilizando as boas práticas do protocolo HTTP, nós usamos um header já padrão, que é o authorization, se coloca o bearer mais o token JWT aqui. E aí, talvez você já até tenha testado o JWT e você usa o bearer por padrão, nunca se perguntou por que existe essa palavrinha aqui. É porque nós temos vários tipos de authorization para poder usar com o protocolo HTTP. Nós vimos lá atrás que eu posso usar, por exemplo, um basic ALF. Então, esse bearer significa que eu estou utilizando aqui um token que está aportando as informações de autenticação.

**[01:51]** Então, o bearer é essa sinalização desse token que contém essas informações de autenticação. Simplesmente isso, porque eu posso usar outros métodos. Beleza. Então, tendo em vista que nós vamos passar esse token, como eu vou lidar com ele aqui? Vamos passar esse token. Como que eu vou lidar com ele aqui? Eu não posso validar isso em cada endpoint da minha aplicação, porque seria inviável. Aqui, como o Express utiliza o Midor, o Midor é executado antes das minhas rotas, é um bom lugar para poder fazer isso. Aí, dependendo da aplicação, da arquitetura que você estiver usando, do framework, você vai ter várias formas de fazer isso. Mas alguns frameworks até têm midranges, mas vai ser antes ali da sua execução. Então, a gente vai fazer assim. Depois aqui do nosso log response request, esse tratamento de erro que serve para os middlers, nós vamos ter um middler que é uma função em que eu recebo requestResponse.

**[02:55]** E tenho aqui um next. Ponto aqui, eu posso ter rotas na minha API que são públicas, que não vão ser necessárias a verificação de token JWT, então posso criar aqui, pelo menos, para que a gente tenha uma pequena lista de rotas que vão ser protegidas. Posso colocar, por exemplo, um barra protected, e essa rota aqui eu só posso acessar ela sem... só posso acessar ela com token. Também barra users, qualquer coisa para frente também tem que ser protegido. Agora, o login não é protegido, ele já é uma própria rota pública. Então, a primeira coisa que eu vou fazer aqui é se isProtectedRoute, eu posso pegar aquela variável ali de cima e como ela é um array eu quero ver se a rota está batendo com o request url.startsWithRoute, ou seja, eu quero ver se a rota aqui da minha request começa com esses prefixos que eu estou colocando.

**[04:06]** Então, eu sei que é a rota protegida. Na verdade, eu vou negar isso aqui. Se não é a rota protegida, eu faço um return next para ele passar o processamento para próximos mid-ranges até chegar onde tem que chegar. Pronto, então aqui eu já resolvo essa questão. Agora o próximo passo é a gente pegar o nosso access token que nós falamos que é o token de acesso na última aula. Então, eu sei que ele está vindo no header da minha requisição, então aqui eu vou pegar header authorization e aí eu vou fazer um replace de onde eu tenho bearer espaço por vazio. Por quê? Aí aqui eu vou ter apenas o token. do JavaScript, cada linguagem também vai ter a sua forma de lidar com isso, porque às vezes, se você está fazendo essa verificação e não foi passado o authorization, ele não existe dentro do seu objeto headers, então cuidado, porque aqui no JavaScript é fácil, colocando essa interrogação, se o authorization não existir, ele retorna undefined aqui para esse access token.

**[05:25]** Mas eu não posso contar que ele sempre vai estar aqui. Então, logo de cara, se eu não tiver o accessToken, eu vou lançar um erro que vai ser accessToken not provided. Pronto. Eu sei que minha rota é protegida, eu não tenho token, eu não posso deixar passar, então aqui eu já quebro logo o meu processamento. Agora que vem aqui a nossa verificação se o token JWT é válido. Então, eu já tenho a biblioteca JWT com o método verify. Nós também temos o método decode. O verify vai verificar com a chave secreta.

**[06:11]** Às vezes, você quer só decodificar o token para poder pegar o payload, mas não fazer a verificação da assinatura. Então, você pode usar isso aqui. Então, eu vou usar o verify, passando o access token, mais a chave secreta que é secret. E obviamente eu posso colocar isso aqui em uma variável de ambiente, mas eu estou colocando hardcoded aqui, porque a gente ainda está começando a fazer as coisas. Então aqui eu tenho o payload. payload tenho o payload e posso fazer um console.log nele. E eu quero continuar o meu processamento. Eu tenho que passar esse next aqui porque senão o middleware trava e ele não vai chegar lá nas minhas rotas de usuário ou outras rotas que eu tenha criado.

**[07:05]** Agora, a questão dessa biblioteca é que se ela não conseguir fazer a verificação, ela vai lançar um erro. Então, é obrigatório que eu coloque aqui um try-catch nela e que eu já posso colocar um res com status 401 com um json aí que poderia ser um message com invalid access token. É que passou qualquer coisa que não conseguiu fazer. Aqui eu não preciso do next, ele já vai quebrar o processamento.

**[07:53]** Pronto. Então, esse aqui é o middleware de proteção. E é aqui que nós estamos fazendo, então, esta verificação. Então, vamos lá. Eu estou rodando aqui a minha aplicação, ela já reiniciou várias vezes. Então nós vamos gerar o nosso token JWT aqui. Ah, eu tinha colocado o e-mail inválido, por isso que ele deu esse invalid credentials ali. Depois a gente vai organizar para ele não quebrar toda vez que tiver sem valid credentials. Então agora vamos gerar aqui um novo token JWT e passar aqui para a nossa chamada. Pronto, criou o usuário ali e olha só, temos aqui o nosso payload já decodificado, bonitinho, como objeto JavaScript.

**[08:49]** Então agora eu só mente com um token inválido que eu consigo acessar as operações. Se eu quiser pegar, por exemplo, esse get aqui, fazer um authorization não passando nada, olha lá, está vendo que ele acaba com um invalid token? que ele acaba com um invalid token, ou se eu fizer a chamada sem, isso aqui depois a gente vai melhorar a questão do tratamento de erro, access token not provided, eu não consigo mais acessar. E aí eu posso pegar esse payload aqui e acrescentar na requisição, posso pegar esse payload aqui e acrescentar na requisição, posso criar um recuser com as informações do payload, formatar isso, fazer uma consulta no banco de dados para poder recuperar mais informações do usuário, e já deixar esse usuário disponível para a rota que vai ser executada ou para a que vai ser executada na minha aplicação.

**[09:40]** Então ela agora está devidamente protegida. Eu fiz algumas melhorias para que o nosso teste possa ser melhor, principalmente para que você possa executar na sua máquina. Antes estava a access token aqui no estilo que a gente pode fazer, mas no arquivo de API Users eu coloquei uma variável aqui em cima que você pode colocar o token e aí ser replicado para todos os endpoints. Estão aqui embaixo, né? Inclusive tem até uma feature dessa extensão que está demorando para sair, que é você reusar variáveis de um arquivo no outro, mas isso ainda não é possível.

**[10:28]** Seria muito legal, né? Mas tem como também você criar um settings.json, colocar um... Não vai ser o caso aqui, mas colocar um token aí para poder ser compartilhado. Deu uma olhada também na extensão da biblioteca porque isso é interessante. Mas agora eu consigo fazer aqui o acesso. Tome cuidado também na hora que você estiver criando, fazendo a chamada aqui de criação de usuário várias vezes, porque tem uma restrição de unicidade no e-mail. Então olha só o que aconteceu. Ele não mostrou a mensagem, mas acabou mostrando aqui o erro que aconteceu. Não mostrou a mensagem, mas acabou mostrando o erro que aconteceu. Não posso clicar aqui várias vezes. Se eu salvar aqui novamente e fizer a chamada de novo, aí vai dar certo porque o usuário sumiu, porque o banco de dados foi resetado.

---

← [Geração de tokens JWT](../m04-jwt-no-backend/f428-m04-a02-geracao-de-tokens-jwt.md) · [Separação do login e melhorias no tratamento de erros](../m04-jwt-no-backend/f428-m04-a04-separacao-do-login-e-melhorias-no-tratamento-de.md) →
