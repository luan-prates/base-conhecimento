---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 2
titulo: "Testes integrados do endpoint de criação de gênero"
duracao: "10:56"
status: transcrita
conteudo_id: 8866
video_id: "a847287b-012d-40e1-a359-798ad0884c9f"
temas: []
---

# Testes integrados do endpoint de criação de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Criando controller de gênero](../m14-api-de-genre/f330-m14-a01-criando-controller-de-genero.md) · [Implementando o endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a03-implementando-o-endpoint-de-criacao-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o TDD da nossa API de criar um gênero novo. Então vamos lá, a gente está dentro aqui de Infrastructure ainda, então o Source a gente não vai ficar no Main, a gente vai para os Testes. Deixa eu expandir isso aqui para ficar um pouco mais fácil de visualizar. Tem Infraestrutura, temos API e aqui a gente tem o teste de categoria, da API de categoria. Então a gente vai criar um novo cara, General API Test, e a gente vai fazer igual fizemos aqui no de categoria. Então pô, Controller Test, injetar esses dois caras, então vamos trazer para cá, agora deixa eu colapsar.

**[00:45]** Beleza, então Controller, só que a gente vai testar o General API, importante mudar. Beleza, vamos trazer aqui então estes dois caras também, show de bola. E a gente vai trazer o Create General Use Case, que é o caso que a gente vai estar testando agora, e a gente vai usar o Mockbin nele. Como a gente está fazendo um teste de Controller, o Spring não vai injetar services, que seria a implementação desse cara. Então a gente tem que usar o Mockbin aqui. Beleza, então vamos lá, vamos começar com o primeiro cara aqui, o primeiro de todos. Public void, given a valid command, então vamos fazer o cenário feliz.

**[01:33]** When calls create general should return general id. Agora, vamos lá, a gente já conhece, isso aqui é receitinha de bolo. Final var expected name igual ação. Final var expected categories igual a list. Vamos passar uns id quaisquer aqui, não vai fazer diferença para a gente. Final var expected is active igual a true.

**[02:22]** Agora, new create general request expected name, expected categories, expected is active. Final var a, vamos colocar a commands para não confundir com a request do próprio MockMVC. Então vamos deixar ele como um comando aqui. E agora vem o nosso querido Mockito, então como é um Mockbin a gente tem que mocar. When, já deixa até importar estaticamente esse cara. When create use case .execute n, então isso aqui a gente já conhece. Then return create general output from, e aí uma string qualquer.

**[03:16]** Vamos colocar essa string qualquer também no final var expected id. Beleza, e aí a gente vai utilizar ele aqui. Show de bola. Agora vem o primeiro when. Você se lembra como fazer? Então, MockMVC requestBuilders.post, aí eu já vou até importar estaticamente ele para que a gente comece a importar o resto estaticamente também. E aí a gente tem que pôr o nosso querido throwsExceptions no nosso método, pôr o genérico aqui mesmo.

**[04:19]** Beleza, então final var aRequest. Agora a gente vai performar a request, então diz MVC perform aRequest, vamos esperar e vamos printar. Então aqui é MockMVC resultHanglersPrint. Esse print é necessário? Não, nada é necessário. Mas a gente pode deixar aí simplesmente para facilitar nos logs depois. Então a gente tem aqui a response e a gente vai usar agora para fazer os nossos expected, os resultMatchers.

**[05:06]** Então MockMVC resultMatchers.status.created, vamos importar estaticamente para facilitar. Vamos deixar aqui só response mesmo. Vai ser igual a MediaType.application.jsonValue.

**[06:04]** E agora por último, mas não menos importante, a gente vai verificar o id. Então jsonPath.id.matchers.hamcrest.equals2. E expected id aqui também. E a gente pode importar estaticamente esse cara também. Então basicamente fizemos aqui os mocks, depois criamos a request, executamos a request e verificamos o resultado da request. Além disso a gente também tem que usar o verify do mockito. Então vamos verificar que o createGenera foi chamado uma única vez.

**[06:54]** Por padrão o verify é x1, então a gente nem precisa pôr o x1 aqui depois. Com o argumento cmd. E aí a gente vai quebrar uma linha aqui e começar a fazer a verificação do argumento. Então objects.equals expectedName e o cmd.name. Vamos copiar aqui o objects.equals, vamos duplicar a linha aqui. E agora expectedCategories com categories, expectedIsActive com isActive. Ficou de bola.

**[07:40]** Vamos executar, ele obviamente vai falhar porque a gente não tem a implementação feita. E enquanto ele executa e quebra a gente vai fazer o de baixo que é o cenáriozinho infeliz. Então vamos lá. public void given a invalid name when calls createGenera should return notification. Legal, então arroba teste. Nosso metodozinho já falhou aqui embaixo, obviamente. Vamos lá, vamos fazer a mesma coisa aqui, vamos só trazer a grande maioria aqui do corpo de cima.

**[08:27]** Vamos trazer aqui para baixo. A diferença mesmo é que agora a gente vai passar como nulo o nome. E é claro, isso aqui a gente está fazendo mais por semântica. Porque na verdade o que importa é isso aqui de baixo. A gente não vai usar o thenReturn, a gente vai usar o thenThrow new NotificationException. Passando uma mensagem qualquer, essa mensagem não importa. O que importa é esse cara aqui, a Notification com o erro. E aí a gente vai criar ele aqui agora. expectedErrorMessage igual E aí vai ser name shouldNotBeNull Bacana, então vamos passar ele para cá agora.

**[09:32]** Então ele vai fazer o post aqui para o Generous. A gente tem que pôr aqui o nosso throwsException. E agora aqui o responseIsUnprocessableEntity. O location, ele não vai retornar porque ele vai retornar um erro. Então a gente até pode colocar aqui, igual fizemos para o outro. Então new Valid, não vai retornar nada. ContentType continua com a obrigação JSON. E aqui errorSize1, então ele só vai ter um único erro. E aí a mensagem a gente vai verificar agora. Então a message do erro 0 é equal to, lá embaixo do matter, expectedErrorMessage.

**[10:28]** Show de bola. E o Verify vai continuar. A gente ainda vai verificar que ele recebeu uma string nula. Então ele é importante sim. Vamos executar. Vamos tirar e sair disso, ainda mais importante. Vamos executar o nosso teste. Ele também vai quebrar. E aí na próxima aula a gente vai criar de fato a implementação que vai até o caso de uso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando controller de gênero](../m14-api-de-genre/f330-m14-a01-criando-controller-de-genero.md) · [Implementando o endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a03-implementando-o-endpoint-de-criacao-de-genero.md) →
