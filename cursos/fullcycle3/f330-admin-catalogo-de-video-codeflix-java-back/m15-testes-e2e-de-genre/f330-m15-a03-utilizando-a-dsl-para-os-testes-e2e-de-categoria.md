---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 3
titulo: "Utilizando a dsl para os testes e2e de categoria"
duracao: "09:36"
status: transcrita
conteudo_id: 8948
video_id: "319a2a87-a233-47c1-a326-9b64bf58192c"
temas: []
---

# Utilizando a dsl para os testes e2e de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Criando dsl para os mocks e2e](../m15-testes-e2e-de-genre/f330-m15-a02-criando-dsl-para-os-mocks-e2e.md) · [Testes e2e da listagem de gênero](../m15-testes-e2e-de-genre/f330-m15-a04-testes-e2e-da-listagem-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar, na verdade a gente vai replicar, passar todos aqueles métodos BDD da categoria para dentro do nosso mockDSL que a gente fez na aula passada. Então, vamos lá, vamos fechar o gênero por hora, vamos para a categoria. Vamos ver tudo que tem aqui, retrieve, list. Beleza, os métodos de listar e o método de recuperar por AIG. Eu vou recortá-los e vou passá-los para cá, aqui para cima. Então, vou colocar aqui. Vamos começar primeiro com o da listagem. Então, basicamente a gente tem três, e aí eu vou copiar esse último, que ele é mais importante, e vou passar aqui para baixo.

**[00:53]** Esse cara, ele vai se chamar list, de maneira genérica, e o primeiro parâmetro dele agora vai ser uma URL, para a gente reutilizá-lo nos demais lugares. Aqui diz MVC. Beleza, é simples assim. Esse cara agora a gente vai utilizar aqui em cima. A gente não vai chamar mais direto, a gente vai utilizar return list. Deixa eu só pegar o URL aqui. Então, return diz.list, e a gente vai passar todos os parâmetros para lá, mais este aqui. Opa, na verdade é page, search, search, direction.

**[01:46]** Beleza, e é isso aqui. A gente tira daqui, e pronto. Mais um método sendo reutilizado. Deixa eu colapsar aqui, para a gente focar no centro da tela. Eu vou alinhar todos esses caras aqui. Beleza, será que esse aqui também dá para fazer isso? Não dá. Ele ultrapassa ali, mas não tem problema. Vou deixar ultrapassado mesmo. Beleza, então temos o given, temos os lists, e agora falta o retrieve. Então, deixa eu mover esses caras aqui. Default, default, default também. O retrieve, esse vai ser default, mas a gente vai criar um retrieve genérico, que vai ser privado. Deixa eu passar, deixa eu também fazer aquilo que eu fiz aqui.

**[02:33]** Então, colapsar tudo para ficar em uma única linha mesmo. Beleza, e agora que eu vou criar o retrieve. Então, esse aqui, na verdade, ele vai retornar um genérico, ele vai se chamar retrieve apenas, ele vai receber o identifier, não vai ser nenhum id genérico agora, é o identifier. Ele vai receber o class t, então vou colocar um z aqui para diferenciar. Por quê? Porque esse cara, ele justamente vai ser o método genérico que a gente vai usar para todos os outros. Então, ele também recebe uma url. Então, url mais um id, beleza. E aí aqui diz mdc, vai fazer o perform, vai ver se está ok, vai pegar o conteúdo e vai converter para essa classe aqui.

**[03:24]** Show de bola. Então, esse aqui, ele é privado. Para a gente utilizar só a dsl-bd. Ok, então aqui a gente agora não precisa mais desse cara, a gente vai, deixa eu copiar só essa classe, a gente vai chamar return, diz.retrieve, então, bar categories, bar de novo, porque ele vai concatenar com id, beleza. anid e o tipo da resposta, esse aqui a gente vai mudar para identifier, que é o nosso identifier, e aqui é o getValue, é importante esse getValue aqui para não dar problema. Então, beleza. Bom, aqui está ok, agora aqui a gente tem que mudar ali porque a gente está recebendo identifier e não esse cara, então, beleza.

**[04:21]** Mas, em tese, é isso. Deixa eu rodar todos os testes aqui de categoria, e aí agora a gente passou lá para o querido Genra, para o querido mockdsl, e todas as sls de categoria para centralizar tudo lá, não faz sentido a gente deixar mais aqui. E existem outras duas que a gente também pode passar para lá e a gente não fez na última aula, mas agora que a gente vai começar a reutilizar, que é este aqui do delete, então vamos colocar aqui, vamos criar um privado, que vai ser, ele vai retornar result actions igual o da listagem, delete, url identifier, beleza. E aí basicamente é o seguinte, a gente vai colar esse cara aqui, ismvc perform, esse cara aqui a gente vai colocar aqui para cima, então final var a request, a url a gente vai colocar aqui no lugar, e anid, beleza. E aí aqui o perform, a gente vai retorná-lo, perform a request. Beleza, agora a gente até pode criar aqui, given, vamos criar aqui mesmo, opa, é aqui mesmo, antes do given, então delete a category, que é basicamente receber o identifier, então identifier anid, e aí diz delete categories anid, e a gente vai retornar esse cara direto,

**[06:11]** então ele retorna result actions, beleza. Então vamos lá, aqui a gente vai usar esse cara, delete actual id, beleza. E tem um outro que a gente também pode colocar, que é esse aqui, o update, o update também faz sentido estar ali, só deixa eu ver o que ele tá reclamando aqui, ah tá, é o conflito de nome, então aqui a gente vai ter que usar o nome assim, porque esse chama delete, esse cara também chama delete, então ele tá conflitando. Beleza, então agora vamos fazer o update, o update também precisa, vamos colocar aqui, vamos colar, substituir aqui, url, anid, e aí ele vai receber final object body, e aí request body, imvc, perform, e aí eu nem vou deixar o ok aqui, e vou colocar aqui o return direto, e aí aqui no, depois rstu, sem esquecer a ordem do alfabeto, então aqui a gente vai colocar update e category, então recebendo identifier, recebendo um category, update, category, request, e aí a gente vai chamar o update, então update, update, como é que ficou lá o nome? Ah, não mudei o nome,

**[07:58]** então por isso, beleza, agora sim, update, category, id, e o objeto, não é isso? update, string, tá, e ele retorna um result actions, bacana, então, ou seja, isso aqui tudo a gente pode substituir por update, actual id, e aí request body, bacana, vamos ver, o do delete já tá ok, o do update já está ok, e isso aqui é update também, category put, isso aqui também é update, esse aqui também é update, esse aqui é um simples get pra testar o not found, ok, e aqui já tem os givens, beleza, então, já está, opa, vamos otimizar os imports aqui, vamos identar o código aqui também, otimizar o import, identar o código, e rodar todos os testes pra garantir que tudo continua passando, e que o nosso mockdsl está cada vez mais rico, então se eu abrir aqui a abinha de structure, a gente já consegue ver, então, delete a category, given a category, list, list, list, retrieve, update, e aí começa a parte de gênero, bacana, né?

**[09:20]** Show de bola, vamos deixar os testes passarem pra garantir que tudo continua funcionando, beleza, todos os testes passaram, espero que vocês tenham curtido mais essa aula, vejo vocês na próxima, tchau, tchau.

---

← [Criando dsl para os mocks e2e](../m15-testes-e2e-de-genre/f330-m15-a02-criando-dsl-para-os-mocks-e2e.md) · [Testes e2e da listagem de gênero](../m15-testes-e2e-de-genre/f330-m15-a04-testes-e2e-da-listagem-de-genero.md) →
