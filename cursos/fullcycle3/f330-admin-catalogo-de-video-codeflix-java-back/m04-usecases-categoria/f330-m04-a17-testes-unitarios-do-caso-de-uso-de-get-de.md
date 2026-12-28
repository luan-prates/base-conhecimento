---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 17
titulo: "Testes unitários do caso de uso de get de categoria por id"
duracao: "09:28"
status: transcrita
conteudo_id: 8351
video_id: "ed441f58-d25f-4849-b12e-9b67bbdfe723"
temas: []
---

# Testes unitários do caso de uso de get de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Implementando o caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a16-implementando-o-caso-de-uso-de-delete-de-categoria.md) · [Implementando o caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a18-implementando-o-caso-de-uso-de-get-de-categoria.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula e na aula de hoje a gente vai fazer o caso de uso de recuperar por ID uma categoria. É um caso de uso bastante simples, é claro, a gente vai começar primeiro agora com os testes e depois implementar o caso de uso de fato. Então, vamos fechar aqui esses caras do delete, vamos fechar aqui esse package main e vamos pro teste. Vou criar um novo package aqui e nesse package eu vou chamar de retrieve, que é como se fosse recuperar, porque dentro dele vai ter o get e o list. Primeiro é o get category by id use case test.

**[00:49]** Beleza, então vamos fazer a nossa massa aqui de bolo, receitinha, então moquito extension. Beleza, agora aqui private, default, aí vamos copiar esse nome que é muito grande. Beleza, use case, inject mocks, private receit category gateway, esse cara aqui mock, e aí vamos fazer também já o nosso clean up com o before each. Aqui a gente vai chamar o moquito.receit category mock. Ok, então já temos a base e o que a gente vai fazer de teste aqui. E vem pelo menos três na cabeça, que é o teste de recuperar caminho feliz, o teste de recuperar com id que não existe no banco e o teste de simular o gateway retornando uma exception aleatória. Perfeito, então como é bastante simples também igual o delete, a gente já pode fazer os três aqui e eu vou até copiar o nome deles aqui, public void given a valid id when calls getCategoryShouldReturnCategory.

**[02:22]** Ok, esse é o primeiro deles, vamos ver o outro, vamos copiar aqui o nome também e só modificar, public void given a valid id when calls getCategoryShouldReturnNotFound. Esse cara a gente vai tratar, esse cara é importante, retornar o not found. E agora o último testezinho, public void, deixa eu colar para o cesso aqui para ficar melhor. Então, given a valid id when gateway throws exception should return exception. Ok, então temos os três caras aqui, agora a gente vai começar a implementar.

**[03:12]** Então, bom, nesse que é um getById, a gente vai criar uma categoria, então passando filmes, a categoria mais assistida, e ele está ativo, true, aCategoryFinalVar, então simulando uma categoria persistida anteriormente, aCategory.getId, que é o unexpected id, então já estamos acostumados com isso aqui, e agora a gente vai mocar o comportamento, então também já estamos bem acostumados, então when moquitto.whenCategoryGateway.findById, e aí vamos fazer o import estático aqui, para que ele dê o EQ aqui para a gente, expected id, then return optional.of, e aí ele vai retornar a nossa categoria com o clone, então é importante a gente sempre lembrar do clonezinho aqui.

**[04:30]** Beleza, dito isso a gente pode chamar o nosso useCase, execute, e o nosso execute vai receber o expected id.getValue, finalVar, actualCategory, então ele vai dar para uma categoria, e a gente vai fazer os assertions aqui, a gente vai fazer um único assertion que é CategoryOutput.from, vamos converter a nossa categoria atual, aquela categoria, se que ela é igual a categoria que foi retornada, então a gente garante que é a mesma coisa, a gente até garante uma lógica a mais aqui, e também podemos fazer comparando propriedade a propriedade, igual a gente sempre fez nos demais, então vamos copiar lá, esses três carinhas, vamos fazer diferente, vamos passar esses caras aqui, beleza, beleza, e aí aqui a gente pode comparar esses dois assim, e a gente pode comparar individualmente, expectedName igual ao actualCategory.name, expectedDescription igual ao actualCategory.description,

**[06:15]** youExpectedIsActive, isActive, ok, e a gente pode também comparar as outras opções aqui, que seria assertEquals, aCategory.getCreatedAt, actualCategory.createdAt, getUpdatedAt, e o assertNull, ou equals também, getDeletedAt, ok, então aqui a gente já compara tudo, e depois compara com o front aqui, mas esse cara aqui a gente até pode tirar, então vamos ignorar ele no momento. Beleza, então esse teste está correto, já estamos comparando propriedade a propriedade, inclusive faltou o do id, então expectedCategory.id igual a este id daqui, beleza, agora sim. Vamos para o próximo teste, então vamos comparar aqui given a inverted id when caused to return error, então esse cara a gente não precisa disso aqui, esse cara a gente vai fazer categoria de ponto from 1, 2, 3, então um valor qualquer, aqui ele vai retornar empty, então não vai retornar um valor, e aí aqui a gente tem que esperar o seguinte, actualException, igual a assertions, assertTools, domainException,

**[07:56]** e aí a closure aqui, então esse cara a gente espera, vamos criar aqui em cima, finalVarExpectedErrorMessage igual a uma mensagem, e aí expectedErrorMessage, actualException.getErrors ou .getMessage, a gente vai retornar os dois carinhas aqui, vai comparar com eles, e é isso. Beleza, então esse cara está pronto, agora vamos para o último caso, que é o seguinte, que é um erro genérico aqui no nosso querido gateway, então vamos vir aqui, expectedErrorMessage da mesma maneira, aqui vai ser o thenProNewIllegalState, e aí a mensagem é gatewayError, ok, aqui é IllegalState, e a gente espera que a mensagem seja igual a essa, então no caso uma mensagem sem tratativa. Então vamos rodar o nosso teste aqui, ele vai quebrar, de praxe, tdd, e aí na próxima aula a gente implementa o nosso caso de uso de fato. Então te vejo na próxima aula.

---

← [Implementando o caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a16-implementando-o-caso-de-uso-de-delete-de-categoria.md) · [Implementando o caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a18-implementando-o-caso-de-uso-de-get-de-categoria.md) →
