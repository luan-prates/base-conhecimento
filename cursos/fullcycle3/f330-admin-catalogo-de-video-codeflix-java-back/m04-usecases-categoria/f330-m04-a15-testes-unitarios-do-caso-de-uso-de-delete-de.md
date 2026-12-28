---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 15
titulo: "Testes unitários do caso de uso de delete de categoria"
duracao: "07:03"
status: transcrita
conteudo_id: 8349
video_id: "eab41f51-a809-454d-be07-a1cc4ef61145"
temas: []
---

# Testes unitários do caso de uso de delete de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Dica rápida hooks do junit usando o beforeeach](../m04-usecases-categoria/f330-m04-a14-dica-rapida-hooks-do-junit-usando-o-beforeeach.md) · [Implementando o caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a16-implementando-o-caso-de-uso-de-delete-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a criar o nosso caso de uso de deleção de categoria. Mas claro, assim como a gente fez com os outros, vamos começar pelos testes, praticando o TDD. Então, eu vou criar aqui o package de deletion, nos nossos testes, e vou criar o deleteCategory useCaseTest. Aqui, receitinha de bolo, extendwith, moquito, extensions, vamos colocar private, vamos simular aqui o nosso caso de uso sendo mocado, então default, deleteCategory useCase, esse cara vai ter o InjectMox, vamos ter o nosso Gateway também, esse cara é mocado, já vamos colocar o que aprendemos na diquinha da aula passada, que é o método hooks, então o cleanup, beforeEach, moquito.resetCategoryGateway, e agora sim a gente parte para os testes praticando o TDD. Quais testes te vem na cabeça quando a gente está falando de deleção? Para mim, vem dois, dois principais, até pode ter mais, mas dois principais. O primeiro é o caso caminho feliz, tem uma informação persistida, ele vai receber o ID e vai ser deletado. O segundo caso é, eu estou passando um ID que não é válido, então eu preciso garantir

**[01:42]** que ele tem algum comportamento. E o terceiro caso é, de repente eu recebi um erro do nosso Gateway, e aí a gente vai tratar o não exception. Então, esses três casos, como é um caso de uso mais simples, a gente já pode criar os três aqui. Então, vamos lá, givenAvalidIDwhenCallsDeleteCategoryShouldBeOK, como esse cara não retorna nada, então eu não vou colocar que ele should return alguma coisa, ele só deveria estar OK. Depois disso, quais são os outros testes? Então, givenAvalidIDwhenCallsDeleteCategoryShouldBeOK também, porque se passou um ID inválido, se tem ou não no banco, é indiferente, vamos retornar sempre OK, não vamos retornar o erro, vamos esconder essa informação de propósito mesmo, porque não é muito interessante a gente retornar esse erro. E o terceiro caso é, givenAvalidIDwhenGatewayCallsErrorShouldReturnException, a gente trabalhou com o nome exception vamos trabalhar com esse nome exception também. E o que a gente vai fazer aqui então de teste? No primeiro cenário, a gente vai criar uma nova categoria com os nomes, então filmes, a categoria, mais a seguida, e true, aCategory, final var, então a gente tem a nossa categoria,

**[03:38]** aCategory.getID, vamos pegar o ID da nossa categoria, que a gente vai utilizar ele, então esse cara é o expectedID, e aí agora o que em tese a gente tem pra fazer? Um, mocar o comportamento, então como é que a gente moca o comportamento de um método que é void, que não tem retorno? Primeiro de tudo, a gente não precisa fazer nada, porque aqui já é um arroba mock, então quando for executado um método dentro do category gate, como é chamado pro deleteById, que é void, ele não retorna nada, então ele não tem problema, não faz nada. Mas, se a gente quiser mocar, a gente não consegue mocar utilizando aquilo que a gente conheceu com o when, moquito.when, a gente tem que fazer diferente, a gente tem que fazer um doNothing.when, a gente tem que colocar o que será feito antes e depois no quando, então seria por exemplo, eExpectedID, a gente até pode importar estaticamente aqui esses caras, então faça nada, não faça nada, quando eu chamar o deleteById, e aí a gente pode chamar o caso de uso, executeExpectedID.getValue, então aqui a gente vai passar o ID da string, e a gente vai assertDoesNotThrow, vamos colocar um assert aqui de que ele não lançaria, a gente não espera que lance exception alguma, e a gente também vai colocar um moquito.verify, que o nosso category gate foi chamado uma única vez no deleteById com o expected, ok?

**[05:38]** Dessa forma a gente faz toda a validação, vamos fazer a mesma coisa aqui para o de baixo, só que aqui a gente não vai criar um ID antes, a gente vai criar um ID genérico, e aí a gente não vai fazer nada quando vier esse ID, garante que foi uma única vez, tá? Esse teste galera, esse teste ele é meio, abre aspas, inútil, porque a gente não está trabalhando com a persistência de fato, mas é interessante a gente deixar aqui para deixar um teste explícito, e se eventualmente alguém for fazer algo do gênero, a gente tem um cenário que fala exatamente quando vier uma invalidade, o que eu espero que faça, então os testes são interessantes ficarem explícitos.

**[06:26]** E agora vamos para o último que é, tem uma categoria, tem uma validação, só que aqui a gente vai usar o doTroll, então doTroll new IllegalStateException GatewayError, e aqui a gente vai fazer um assertTrolls, porque a gente espera que venha esse cara, que ele venha isso, e a gente espera que tenha sido chamado uma única vez passando esse nosso ID, combinado? Bom, os testes são esses, e vamos logo para a próxima aula para implementar de fato esse nosso use case, vejo você lá!

---

← [Dica rápida hooks do junit usando o beforeeach](../m04-usecases-categoria/f330-m04-a14-dica-rapida-hooks-do-junit-usando-o-beforeeach.md) · [Implementando o caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a16-implementando-o-caso-de-uso-de-delete-de-categoria.md) →
