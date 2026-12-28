---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 3
titulo: "Testes da entidade categoria"
duracao: "10:12"
status: transcrita
conteudo_id: 10890
video_id: "e99edb35-3da4-41ab-a442-b470fa43f83e"
temas: []
---

# Testes da entidade categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Adicionando validações na categoria](../m04-agregado-de-categoria/f334-m04-a02-adicionando-validacoes-na-categoria.md) · [Criando a interface do gateway de categoria](../m04-agregado-de-categoria/f334-m04-a04-criando-a-interface-do-gateway-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E nessa aula a gente vai trazer os testes do nosso agregado de categoria, que a gente já trouxe aqui as validações, o agregado, algumas exceptions, a gente até pode excluir esse dummy, não faz mais sentido. E vamos trazer agora o teste. Então, estou aqui com o meu pacote de teste aberto, eu vou dar um alt insert aqui, criar um novo pacote chamado category. Vou vir aqui no pacote category e vou trazer todo o nosso teste pra cá, e vou trazer a parte dos fixtures também. A gente já pode trazer os fixtures aqui também, já faz sentido.

**[00:49]** Vou trazer aqui a categoria. A diferença é que aqui agora a gente não tem o newCategory, a gente vai ter que instanciar. Vamos fazer o seguinte, vamos apagar esse cara e vamos trabalhar sempre com novas instâncias aqui agora. Então, category.withid.random.toString.replace isso aqui para isso aqui, que ou seja, tirar os traços. O nome. Aulas. Descrição. Conteúdo. Gravado. E aqui, Instant Utils.

**[01:36]** A gente nem trouxe também, vamos aproveitar pra trazer já a parte de útils aqui. Instant Utils. A gente já traz pra cá, alt insert, package, utils, trazendo aqui ele. Ele tá truncando pra micro, mas vamos truncar para milis aqui, que a precisão de microsegundos pra gente aqui já não importa. Então vamos trazer milis, milis já tá bom o bastante. Isso vai ser importante depois também quando a gente estiver trabalhando com Elasticsearch, mas mais pra frente eu conto pra vocês. Instant Utils.now. Replica 1, 2, e esse aqui ele é nudo, porque ele não vai estar.

**[02:27]** E aí também true aqui, porque ele tá ativo. Beleza, já temos as aulas, agora eu vou trazer aqui as lives. Então, lives, conteúdo, ao vivo, ativo, pá pá pá também já temos os dois features aqui. Beleza. Stand Unit Test. Vamos ajustar os imports aqui. Category.newCategory. Given a valid params, when calls, new category, instantiate, vamos fazer aqui o seguinte, é um botão, when call, if, then, instantiate a category. Ok, então vamos passar aqui, if, name, description, expected, isActive.

**[03:18]** Ok, vamos trazer o resto então. A gente precisa agora do created, na verdade, expected, vamos colocar expectedDates como um todo. E aí aqui, instantiate.now. Porque daí a gente já passa os três como essa data, e tá faltando o id, claro. ExpectedId aqui, a gente vem aqui, id.random.toString. Aqui não vai fazer diferença, vamos pôr aqui mesmo. Fechou. Então já temos a nossa categoria sendo instanciada. Acerte not new, acerte, na verdade aqui a gente já pode acertar equals, porque agora a gente já tem o id aqui passado.

**[04:11]** Name, name, description, active. Aí aqui a gente vai tirar e duplicar isso aqui. Então, na verdade, vamos duplicar o correto. A gente duplica uma vez, expectedDates, createdJet, e aí duas vezes para o updated e para o deleted. Perfeito. Bom, uma vez feito isso, a gente já pode partir para o segundo teste de instanciação, que é o ifCategory. Ou seja, a gente tem aqui uma categoria, que ela já está acertada aqui em cima.

**[04:58]** Aí o que a gente vai fazer agora é o seguinte. E aí o que a gente vai fazer é finalVar actualCategory igual a category.if, passando essa categoria aqui. E aí a gente vai simplesmente comparar a category, que era o que ele deveria ser, com esse cara aqui, para ver se ele está correto. Então, given, when, then. A gente não pode esquecer dos givens, when, then, para deixar bem separadinho aqui o nosso teste, para ficar claro de ler na hora que alguém for ler, given, when, then.

**[05:46]** Beleza, agora vamos para a parte de given, when, calls. Ok, vamos para a parte, então, das validações. Vamos trazer aqui para baixo. Deixa só eu deixar o expectedName para cima, mover isso aqui para cima, e vamos tirar esse cara aqui. Vamos importar domainException, throwsValidationHandler, expectedErrorCount, acabei apagando o expectedErrorCount, mas vamos lá. expectedErrorCount é igual a 1, e expectedMessage é igual a isso aqui.

**[06:36]** Vamos lá copiar a mensagem. Name should not be empty. Perfeito. Invalid no name, agora a gente vai fazer o teste por invalid empty name. Então aqui, string vazia. Invalid name, isso aqui vai para vala, não estamos validando. Invalid name também não, description também não. Given a valid false isExed when call update, activate no activate, update, update, isso aqui tudo vai para vala, a gente não tem mais esses métodos. O que eu vou fazer? Vou copiar e colar esses dois para a gente mudar para id, porque a gente também está validando esse cara.

**[07:24]** id, a diferença agora é que aqui é var, aulas, o id aqui agora é nulo, string, e agora a mensagem aqui é identificador. Vou copiar esse cara aqui, agora a gente vai passar para cá, e esse cara aqui é, beleza, então empty id aqui. Na verdade é isso, empty id. Vamos rodar todos os testes aqui da nossa categoria para ver se tudo está passando. Um quebrou aqui.

**[08:10]** Ah tá, ele está comparando só o hash code, obviamente. Deixa eu ver se eu tenho um aqui. Acerte, acerte, acerte, true, not null, all, false, timeout, acerte same? O que seria o acerte same? Acerte expected and actual refers to the same object. Não.

**[08:59]** Não, não é isso que a gente quer. Então vamos fazer o seguinte, vamos fazer o seguinte, vamos, cadê aqui? Vamos trazer e comparar tudo. Actual, e a diferença aqui é que a gente pode passar realmente, a gente pode passar para realmente, passar esses caras aqui para garantir que eles são iguais. Description, active, created yet, updated yet, deleted yet.

**[09:50]** Perfeito, agora ele vai passar. Show de bola. Bom, é isso. Todos os testes do nosso domem estão passando com sucesso. Eu espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Adicionando validações na categoria](../m04-agregado-de-categoria/f334-m04-a02-adicionando-validacoes-na-categoria.md) · [Criando a interface do gateway de categoria](../m04-agregado-de-categoria/f334-m04-a04-criando-a-interface-do-gateway-de-categoria.md) →
