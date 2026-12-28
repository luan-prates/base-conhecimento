---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway plan"
aula: 1
titulo: "TDD e implementação do método planOfId"
duracao: "18:22"
status: transcrita
conteudo_id: 13250
video_id: "03ad6883-cfbf-4d96-913c-38f6affe38e4"
temas: []
---

# TDD e implementação do método planOfId

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway plan](f335-m15-gateway-plan.md)

← [TDD e implementação do método accountOfUserId](../m14-gateway-account/f335-m14-a08-tdd-e-implementacao-do-metodo-accountofuserid.md) · [TDD e implementação do método save](../m15-gateway-plan/f335-m15-a02-tdd-e-implementacao-do-metodo-save.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, estamos agora começando o módulo de repositório do plan. Então, bora lá. Não vai ter novidade aqui. A gente já fez o repositório do account e aí vai ser a mesma coisa para o plan. Então, vou criar uma nova classe aqui, né. Plan.jdbc.repository.implements.plan.getway. Aí aqui a gente vai depender do database.client. Deixa eu baixar o database e vamos depender também. Agora, lembra-se que sem plan.events não temos, né. Então, é só isso mesmo. Só dependemos do database.client.

**[00:58]** Final.objects.requiresName. Beleza. E ele é 1.arroba.repository. E o nosso plan.inmemory por enquanto não vai ser nada. Beleza. O next.id a gente vai retornar plan.empt porque a gente tá trabalhando com auto-incremento do banco. E aí o resto a gente vai implementar cada método uma olazinha. Então, eu vou agora focar aqui na criação do nosso teste. Então, vou criar aqui um createTest. Stands de abstractRepositoryTest. E aí a gente pode começar já a fazer os testes. Então, vamos começar da mesma forma que a gente fez pro account, né. Que é buscando um por id. Ah, e inclusive tem que ter esse testezinho de dependences também, tá bom. Então, eu vou trazer esse cara aqui pra gente fazer bem parecido. Aqui, na verdade, é plan.repository. O plan.repository vai ter a tabela dele, que é plans.plan.table. Acho que aqui eu vou até renomear para account.table. Deixar no singular porque é do agregado account, do agregado plan. Aqui eu vou quebrar uma linha e vou criar o plan.jdbc.repository. E a gente vai chamar de plan.repository. E aqui basicamente é

**[02:39]** plan.repository igual a new plan.jdbc.repository com o adapter do jdbc.client. Count plans, né. Toda essa estruturinha a gente vai ter a mesma, né. Então, count plans, jdbc, passando o plan e fazer o getter aqui, plan.repository, aqui. Bacana. Então, temos o nosso plan.repository. E a gente vai fazer o mesmo esquema de SQL, né. Vamos lá nos resources. Vou cadastrar um novo diretório aqui chamado plans. Só que esse plan, ele tem que ser moveDirector. Ele tem que ficar debaixo de SQL, não debaixo de accounts, então, aqui. Ali a gente tem o seed, eu vou até copiar o seed, não sei se vou precisar, mas seed, plan, não sei, plan master. Beleza. Acho que no fim a gente não vai reaproveitar nada, né. Então, insert into plans, id não tem, deixa eu até ver o que a gente tem de plan, plan, plan, plan. Split right. Ah, a gente nem fez a tabela ainda, né. Vamos começar pela tabela, na verdade. Já estava acelerado e esqueci da migration. Vamos começar pela migration, creio que depois vai ficar mais fácil, né. Então, accounts, beleza, beleza.

**[04:17]** Então, aqui embaixo, create table plans. Aí, reparem que eu estou fazendo na mesma initial, não estou fazendo uma migration por tabela. Como a gente ainda nem subiu esse nosso projeto, então eu vou fazer tudo junto na inicial aqui mesmo, que apresenta zero problemas, né. Então, vamos lá. Quem que a gente vai ter aqui de plan? A gente vai ter o id, que é int, not null, primary key, auto increment. A gente vai ter version, small int, not null, default zero. A gente vai ter name, que é um varchar not null. Varchar not null, e aí a gente pode deixar 255 mesmo. A gente vai ter description. Description, varchar com máximo de 4000, not null. A gente vai ter o active, que é um booleano, not null, default false. Depois, currency e amount. O currency, na verdade, é um char 3, not null, porque ele é a especificação standard. E o amount, que é decimal 15,2 de casos. Então, basicamente, é isso

**[06:16]** que a gente precisa para a nossa tabela de plano. Então, eu vou até colocar aqui o split right para a gente fazer o seed aqui. Então, version, name, description, active, currency, amount. Values, version 1, name, master, description, active, true, currency, BRL, e amount, sei lá, 20. Acho que isso já é suficiente. Então, vamos deletar isso aqui.

**[07:18]** Vou trazer isso aqui lá para o nosso teste. E esse aqui é plans master. Então, o expected id, a gente não tem. Expected version 1, expected name, é, na verdade, uma string chamada master. Expected description é isso aqui. Expected active é igual a true. Expected currency é igual a BRL. E expected amount é igual a 20.0.

**[08:17]** Então, é basicamente isso. Aqui é count plans, deveria ter 1. Given persisted plan, when quered successful, should return it. Então, aqui a gente vai no plan repository, plan of id, a gente tem que ter o id dele, na verdade, id igual a 1. Então, vou até inserir aqui, id igual a 1. Expected id, id new plan id 1, long value.

**[09:11]** Beleza, colocamos 1 aqui e vou dar um get do plano. Expected id, expected version, expected description, expected active, expected price, na verdade, a gente é o price. Então, price money ponto new money, que recebe o currency e recebe o amount. Expected price, e aí é isso. Então, vamos executar, vou dar o nosso testezinho, e a gente implementou a query.

**[10:08]** Agora não lembro se a gente implementou a query. A gente não implementou a query, na verdade. Então, o nosso teste já falhou, ele falhou aonde? Vou até deixar rodando enquanto a gente faz a nossa implementação. Basicamente, final var sql igual a select, e aí cada um dos componentes aqui, vou até colocar do lado, select id, eu posso copiar isso aqui, então, from plans where id igual a 2.id, e a gente vai basicamente chamar dis.database.query1 sql, mapa de id para anid.value, até eu calhei um cast aqui para o object, achei que dava para enganar o compiler ali, mas, beleza.

**[11:31]** E por fim, o nosso plan mapper. E aí o plan mapper, vou colocar aqui embaixo, private static row map, que retorna um plan. return rs, basicamente, e a gente vai ter um return new, return plan, plan with rs.getLongId rs.getString, getIntVersion, getStringName, getStringDescription, deixa eu só ver aqui, plan id, version, name, description, active, tem as outras informações ali que a gente quis mapear, deixa eu ter que fazer essa atualização, então, esse cara aqui, um new plan id, version, string, name, description, active, getBoolean, depois, new money, rs.getStringCurrency,

**[13:17]** rs.getDoubleAmount, e aí, rs.getObject, createdAt, do tipo, instant.java, e aí são três instants aqui, que é o createdAt, deletedAt. E esse cara a gente não tem aqui, então a gente precisa colocar, a gente precisa colocar, é, acho que é, talvez é interessante a gente colocar assim, então vamos colocar aqui, deixa eu fechar as outras lá, deixa eu só dar um espaço maior pra ela.

**[14:08]** Faltou, então, o createdAt, updatedAt, deletedAt. O createdAt, a gente pode colocar, é no formato data americana, né, de 2024, traço o mês, 4, traço hoje é dia, sei lá, 28, espaço, 10, 57 e 11, ponto qualquer milis aqui. Então, esse é o createdAt, o updatedAt eu vou colocar com, sei lá, um minuto diferente, como se a gente tivesse mudado ali pra outro período, e esse cara eu vou deixar desativado, né, vou colocar um deletedAt também com 2 minutos a mais, então aqui é um 9.

**[15:02]** E aí eu vou deixar aqui com false, show de bola. E aí lá no nosso V1 initial, né, na verdade a gente precisa colocar a data aqui, então vou copiar essa data, colocar 3 aqui, que é createdAt, deletedAt, updatedAt. UpdatedAt é not nulo, deletedAt é nulo. Aqui, beleza, já temos esses caras, a gente tem que colocar aqui também, então createdAt, updatedAt, deletedAt. Beleza, e o nosso teste aqui, né, e aí tá faltando justamente esses caras, então, createdAt, deletedAt, updatedAt, e aí var expectedCreatedAt igual, vamos pegar a data aqui, essas 3 datas respectivas, vou comentar aqui, então essa é a primeira, a gente pode usar o instant.parse, e aí a gente coloca um T aqui no meio, e um Z aqui no final.

**[16:37]** E aí vamos fazer isso para as outras também, então updatedAt, deletedAt, updatedAt, deletedAt, Z, C. Então agora a gente tem todas as datas aqui, createdAt, updatedAt, deletedAt, e para dar certo com as datas, lembrando, é fundamental ter esse carinha aqui, colocando tudo em UTC, senão ele não vai dar match na data, porque na hora que ele chama o wrapper na urs.getInstant, ele vai tentar converter usando o timezone da sua máquina, então é importante já setar como UTC.

**[17:37]** Sqlplans, seedplans, master, não foi encontrado, deixa eu ver, sqlplans, seedplans, vamos lá de novo, agora passou, tá, o expected na verdade é false, e show de bola, então temos o primeiro método do nosso plan repository prontinho.

---

← [TDD e implementação do método accountOfUserId](../m14-gateway-account/f335-m14-a08-tdd-e-implementacao-do-metodo-accountofuserid.md) · [TDD e implementação do método save](../m15-gateway-plan/f335-m15-a02-tdd-e-implementacao-do-metodo-save.md) →
