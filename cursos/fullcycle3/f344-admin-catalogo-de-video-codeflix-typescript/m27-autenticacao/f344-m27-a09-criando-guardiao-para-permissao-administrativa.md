---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 9
titulo: "Criando guardião para permissão administrativa"
duracao: "11:54"
status: transcrita
conteudo_id: 12213
video_id: "54644b26-24ce-4231-ad27-37187ca0d68d"
temas: []
---

# Criando guardião para permissão administrativa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Criando permissão administrativa no Keycloak](../m27-autenticacao/f344-m27-a08-criando-permissao-administrativa-no-keycloak.md) · [Implementando testes com a autenticação nos endpoints](../m27-autenticacao/f344-m27-a10-implementando-testes-com-a-autenticacao-nos.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuamos a saída aqui do nosso CodeFlex, a chave do catálogo. Na última aula, nós criamos ali a permissão administrativa no QCloak, utilizando lá uma Helmy role. E agora nós vamos criar um guardião no Nest para poder descrever essa lógica. Nós vamos verificar se o usuário está associado com essa role específica para poder permitir que ele tenha acesso à parte da nossa API administrativa. Então, bora lá. Eu posso utilizar o próprio guardião como referência. Eu vou criar um novo aqui, vou chamar de checkIsAdmin.

**[00:49]** Então, vou chamar de checkIsAdmin, guard. E vamos limpar tudo isso aqui. Quero nada disso e fecho o meu método. A primeira coisa que eu quero verificar é isso aqui que só vai fazer sentido para HTTP. Então, posso colocar o contexto também. Isso aqui é uma segurança, se não for HTTP, ele vai passar direto. E agora, para poder fazer essa verificação, se ele tem aquela... A gente viu isso aqui na última aula, para ver se ele tem exatamente isso aqui. Eu preciso do token? Não, né? Não preciso do token. Por quê?

**[01:38]** A gente vai considerar que nós vamos fazer a nossa autenticação formal ali em duas etapas. Eu vou ter a parte de autenticação e autorização é onde eu estou. Então, não é da minha alçada, do meu guardião, ficar conhecendo o token, ficar capturando ele de header da request. Eu estou partindo do princípio que eu já estou autenticado. E como eu sei se eu estou autenticado? O meu guardião de autenticação pega as informações do payload. Então, a gente já vai ter o objeto decodificado do payload do token no request user. Então, vai ser essa informação que eu vou pegar aqui.

**[02:27]** Então, primeiramente, eu quero pegar a minha request do Express. Vamos importar ela aqui. Ela já está aqui em cima? Ótimo. Então, a primeira coisa, eu quero ver se eu tenho... Posso até ver se eu tenho user em request. Porque se eu não tiver, o que eu vou fazer? Authorize it. Inclusive, se a gente está usando... Esse aqui... Aqui eu poderia, talvez, pensar em retornar um forbidden. Porque nós temos dois status codes que são propícios para essa questão de autenticação e autorização, que é o unauthorized 401 e o 403, que é o forbidden.

**[03:23]** Como eu não encontrei usuário aqui, significa que eu nem estou autenticado. Então, seria mais adequado o 401 mesmo. O forbidden a gente vai usar aqui mais abaixo. Então, se ele passou desse if, eu vou pegar o payload... Que eu vou ter em request. E a gente vai tentar pegar a role, ou melhor, as roles que tem dentro desse payload. Então, eu vou colocar assim, roles. Aí, eu sei que vai ser payload.helmet. access.roles. Mas eu não tenho garantia que eu vou ter isso aqui no token.

**[04:11]** Eu tenho que sempre lidar de fontomé aqui. Então, eu posso colocar o optional chaining aqui e aqui. Aí, se eu não tiver, aí, se eu não tiver nada aqui no final das contas, eu quero pegar sempre essa role aqui como um array vazio. Porque aí fica fácil para na próxima linha verificar se ele tem aquele admin catalog, que é a permissão administrativa. Aí, aqui, ele está falando que não existe esse helmet.access.

**[05:01]** A gente pode colocar um formato nele. Poderia colocar uma tipagem aqui, se eu quisesse, no mínimo. Vou colocar aqui, usermodel.ts. Aí, eu tenho aqui payload user. Vai acabar tendo um helmet.access com roles que vão ser strings. Então, aqui, eu posso falar que esse cara vai ser do tipo payload user. Aí, não vai dar mais esse erro.

**[05:47]** Mas esse é o optional chaining. Imagina se a gente não tivesse isso no JavaScript. Aí, tem que ver se o payload é objeto. Aí, tem que ver se isso aqui também é objeto. Aí, tem que ver se isso aqui é bem chato e burocrático. Então, agora fica fácil, porque eu posso ver se roles inclui ou até pode ser um indexOfAdminCatalog. Então, se a posição for igual a "-1", significa que eu não achei. Uma das formas da gente encontrar. Aqui, eu faço o forbidden, porque eu tenho...

**[06:39]** Forbidden, ele importou aqui, do nest. Aí, ele retorna ali o 403. Se eu não tiver... E, no final dos contos, return true. Aí, aqui, eu não preciso desse JWT. Então, veja. Eu não quero saber qual é o meio de autenticação que aconteceu. Eu sei que vai ter o user. A partir daqui, se eu quiser pegar qualquer coisa em relação ao seu usuário, eu pego aqui. Mas, vamos fazer aqui, então, as payload user, que eu nem preciso colocar aqui, pronto.

**[07:28]** Então, eu não quero saber se é que é JWT. Eu sei que vai ter aqui um objeto, eu vou lidar com ele. Pronto. Então, fica até mais fácil para eu poder usar esse guardião aqui. Agora, uma vez que eu tenho esse guardião, não precisa nem ser registrado aqui no meu módulo, porque não tem dependência nenhuma. Vamos utilizar lá no CategoriesController. Então, a gente vai utilizar... Deixa eu pensar aqui na questão de... A ordem, pessoal, tem que ser, exatamente, primeiro. A ordem aqui é importante, tá? Primeiro, eu executo o ALF guard e, depois, o nosso guardião de autorização.

**[08:14]** Beleza. Então, agora, já vamos fazer um teste. Deixa eu ver se eu estou rodando com a minha API. Não. Rodei aqui a minha aplicação. Como a gente já tem um token válido aqui, vamos tentar acessar a parte de categoria. Consegui acessar. Então, é só gerar um token nesse formato aqui. Se eu não tiver isso aqui... Vamos gerar um token. Agora, não vai ter essa parte de autorização. Não vai ter. Então, eu vou chegar aqui no meu API HTTP e passar esse token no lugar.

**[09:08]** Ele vai ter que retornar um 403. Depois, eu vou rodar a minha API, claro, né? Pronto. Então, a questão é essa. A gente pode até fazer um payload, um console.log no payload aqui. Está vendo que eu tenho aqui o objeto já totalmente codificado, bonitinho? Então, está funcionando. Aí, eu tenho que voltar aqui no meu dinâmico.

**[09:56]** Beleza. Daria até para poder gerar alguma coisa tipo token válido. Token que não tem essa role de autorização para poder fazer algum tipo de teste. Então, maravilha, pessoal. Pensando aqui em níveis de testes, com o conhecimento que a gente já tem aqui no curso, você consegue fazer esses testes. Eu posso fazer um teste de unidade. Considerando também o off-guard, eu consigo passar aqui um contexto totalmente simulado e ir avaliando o que está sendo feito aqui no final das contas. Aqui que nós temos uma dependência, eu posso... Eu não tenho nada externo. Eu posso gerar aqui o JWTService, porque eu não consigo registrar ele no módulo.

**[10:45]** Então, eu consigo registrá-lo e fazer a avaliação aqui. E como que a gente faria o teste para ver se eles estão funcionando na parte de autenticação e autorização? Criaria um stub controller registrando no módulo, colocando um guardião, os dois, ou um dos dois, e fazendo ali a chamada usando o super teste. Porque nesse caso aqui a gente precisa, de fato, de um HTTP acontecendo, mas aí seria um contexto pequeno que a gente não estaria fazendo um teste para valer. Mas eu vou mostrar para vocês como que a gente faz aqui uma organização dos testes end-to-end, porque se eu começar a espalhar essa autenticação para os controllers, os nossos testes end-to-end já vão quebrar.

**[11:39]** Inclusive, o de categoria já quebrou. Porque se eu fizer aqui qualquer chamada, ele vai ser sempre 401, porque não está autenticado. Então, a gente precisa consertar isso aí. Então, vamos evoluir na nossa saga. É isso aí e até a próxima.

---

← [Criando permissão administrativa no Keycloak](../m27-autenticacao/f344-m27-a08-criando-permissao-administrativa-no-keycloak.md) · [Implementando testes com a autenticação nos endpoints](../m27-autenticacao/f344-m27-a10-implementando-testes-com-a-autenticacao-nos.md) →
