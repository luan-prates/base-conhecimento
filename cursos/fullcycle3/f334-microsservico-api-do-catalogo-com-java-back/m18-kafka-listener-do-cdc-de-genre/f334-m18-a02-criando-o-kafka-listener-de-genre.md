---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do cdc de genre"
aula: 2
titulo: "Criando o kafka listener de genre"
duracao: "12:30"
status: transcrita
conteudo_id: 12647
video_id: "fa09093c-3d69-4edd-965d-f66dc249c313"
temas: []
---

# Criando o kafka listener de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do cdc de genre](f334-m18-kafka-listener-do-cdc-de-genre.md)

← [Criando o genre rest gateway](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a01-criando-o-genre-rest-gateway.md) · [Testes de regressão do kafka listener de genre](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a03-testes-de-regressao-do-kafka-listener-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E bom, com o nosso gateway pronto, a gente já consegue criar o nosso listener do CDC. Então, vamos fazer o seguinte, a gente vai copiar com base na categoria. Out of Set Earliest, aqui vai ser Genres, Grupo ID, Catálogo Service O Grupo ID poderia ser Catálogo Service Genres, Catálogo Service, enfim, poderia ser Um individual para cada um, mas não vai fazer muita diferença aqui para a gente agora Concurrency 1, beleza, temos aqui a configuração Max Assemblies 4, Então vamos até o Kafka, CategoryListener, vou fazer um copy aqui e vamos renomear para Genre. GenreListener, aqui a gente não tem o GenreEvent ainda, a gente vai criar já já, mas a gente já tem o genre gateway dentro de infrastructure, a gente tem o save genre e também temos o delete genre. Beleza, eu vou apagar aqui o construtor porque daí a gente manda criar do zero, alt insert construtor com os três caras. Final, Final, Final e aqui vamos fazer o que a gente já conhece bem que é o Object.RequiresNoNull. Show de bola! Kafka Listener, Kafka Consumers, vamos mudar aqui para categories, categories, categories, genres,

**[01:47]** consumer, genres, max, retry, delete genre, e aqui é gente vai precisar de um map, it.name, it.active, it.categories, it.createdEdge, it.updatedEdge, it.deletedEdge.

**[02:41]** Ou seja, estamos mapeando o genre DTO para o input do caso de uso e depois passando para o caso de uso. Aqui, genre was not found on DLT. E aí, para DLT, vamos tirar, né? Vamos fazer igual fizemos o WordCastMemory. Vamos deixar o DLT vazio. Não vamos fazer nada com ele por enquanto. Beleza, vamos só agora criar então o genre event que vai ser parecido com esse, porque a gente só vai precisar do id, genre event. Aqui tem o id, show de bola.

**[03:29]** Aqui, genre event, e aí, genre message type. Esse cara aqui pode ser privado. A gente não vai usar ele em outro lugar. Beleza, então temos o nosso listener aqui, deixa eu, opa, de novo, deixa eu criar um teste, genre, tô de bola, e aí aqui eu vou só copiar o do category, na verdade, eu vou trazer todos os testes do category, porque novamente eu sei que eles estão bem elaborados. Abstract, em vez de cá fica test, e vou colar aqui. Delete, Genre Use Case.

**[04:30]** Save, Genre Use Case. Genre Gateway dentro de Infrastructure. Genre Gateway. Genre Listener. Esse aqui é os tópicos de gênero então genre topics e o argument matter beleza, teste genre topics vamos só mudar aqui pra genres beleza gêneros beleza e viva de responsa foi um handler chute me trai em que o gols tudeia que beleza que a gente tem que fazer aquele ajuste a gente fez porque esse membro então a somar que tem de quatro ele vai tentar quatro vezes até mudar para dt é marcar tem que ter um Max attempt DLT 1 Ah tá, beleza Vamos lá no Cast Member e trazer Aquele latch, esse latch aqui, vamos trazer pra cá Então ele vai vir 4 vezes aqui e fazer o countdown E na verdade aqui pra todas as vezes a gente vai dar troll não precisa desse cara e aqui quando vier no DLT a gente vai dar um um countdown também e aí o let vai avançar genre topics genre listener

**[06:12]** e aí genre listener aqui, beleza give an update operation when process goes ok should end the operation, beleza, então vamos trazer aqui o genre tech. Aí aqui vai ser o genre event. Tech event. Esse é o update. Então vai ter o antigo e vai ter o novo, que é só o id, não vai fazer diferença. então vai ter o antigo e vai ter o novo aqui é só o id, não vai fazer diferença aqui a gente vai devolver um new save genre use case output passando o na verdade é o tech id save genre e no gateway a gente vai retornar um dto então a gente pode retornar na verdade o genreDto.from e a gente pode passar o tec aqui maisolver um general.do, vai receber um cara e vai retornar o new general.do. active, categories, createdAd, deletedAd, beleza. E aqui save genre gateway uma única vez passando o N na verdade.

**[08:10]** A gente não precisa fazer essa verificação aqui agora. Na verdade acho que é importante fazer essa verificação porque a gente tem que garantir que o que está passando aqui para o genre está correto. Então o que eu vou fazer é o seguinte ref eq passando um new input na verdade o new input, deixa eu ver se a gente criou, não criamos, então vai ter que ser tech.id, tech.name, tech.active, tech.categories, createadjet, createadjet e o deleteaddit. Beleza, agora sim. Vamos precisar disso aqui.

**[09:12]** GivenCreateOperation, então é basicamente a gente está mapeando só o id, mas se a gente quisesse a gente poderia mapear tudo, não só o id, porque não vem só o id, ele vem tudo pertinente do gênero mas tá tudo bem vamos retornar aqui então news save genre output tech id na verdade isso aí pode ser a mesma coisa aqui tá trazer pra cá então beleza beleza, given delete operation and process goes ok, então vamos lá, delete operation, o create na verdade o tech event é aqui e o before é o tech event.

**[10:29]** E esse aqui é o genre topics e aqui é new input tech.id. É isso? Eu acho que é isso. Vamos rodar todos os testes então. Para ver se está tudo passando bonitinho.

**[11:16]** Só fazer uma correçãozinha aqui, vamos nos outros, vamos fazer essa correção semântica. Então aqui, invalid response, beleza, update, beleza, create operation. No create, o before é nulo e no delete o after é nulo. Beleza, vamos corrigir agora o do categoria. beleza, vamos corrigir agora o do categoria, o delete, o after é nulo e no create o before é nulo e no cast member eu gostaria também de fazer uma outra mudança aqui, um improvement aqui na verdade aqui no save to cast member a gente está chamando esse from timestamp mas esse cara pode ser nulo então if igual a nulo return nulo só um if guard aqui é um pequeno e beleza, então estamos prontos para a próxima aula.

**[12:29]** Até breve!

---

← [Criando o genre rest gateway](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a01-criando-o-genre-rest-gateway.md) · [Testes de regressão do kafka listener de genre](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a03-testes-de-regressao-do-kafka-listener-de-genre.md) →
