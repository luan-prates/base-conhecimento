---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 21
titulo: "Teste do CreateCastMember simples"
duracao: "13:53"
status: parcial
conteudo_id: 8979
video_id: "04dbbe82-1d0d-4a00-979e-e3852f75e00a"
temas: []
---

# Teste do CreateCastMember simples

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Setup para os testes de integração dos UseCases](../m13-infra-castmembers/f336-m13-a20-setup-para-os-testes-de-integracao-dos-usecases.md) · [Teste do GetCastMember](../m13-infra-castmembers/f336-m13-a22-teste-do-getcastmember.md) →

## Transcrição

> A legenda da plataforma termina em 09:16 de 13:53. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Bom, então, bora lá fazer o nosso primeiro teste aí, né, do CREATE CAST MEMBER Que vai ser o teste, bom, só vou criar um CAST MEMBER normal, então Vou vir aqui, né, vai ser um PUBLIC A gente já sabe que ele vai ser assíncrono, então TASK Ah, bom Vai ser CREATE CAST MEMBER mesmo CREATE CAST MEMBER Ok, só quero que ele crie ali E vou checar se ele criou Belezinha, vou vir aqui nesse TASK, né, exportar Nosso TRIDING Aqui também eu vou falar, aqui é um FACT E o DISPLAY NAME será NAME OF Opa! CREATE CAST MEMBER CREATE CAST MEMBER, ok Também a gente vai fazer com o nosso TRAIT TRAIT Vamos fazer assim, vai ser melhor Vai ser melhor TRAIT Bom, aquele preencheu, mas preencheu um pouco errado, né Esse cara aqui vai ser INTEGRATION APPLICATION E aqui a gente vai falar que a gente está testando, né, o nosso CREATE CAST MEMBER TRACK USE CASE Ok Aqui ele está dando ruim, porque Acho que ele não está como assíncrono, né CREATE CAST MEMBER E aí o que a gente vai fazer, né Primeiro a gente vai, na verdade a gente não precisa Criar nenhum CAST MEMBER Aqui, né, a gente vai precisar Do repositório, né, e também De um UNIT OF WORK

**[01:40]** Ok, é isso que a gente vai precisar aqui, então Então vamos aí pegar o nosso DB CONTEXT VAR Na verdade o repositório primeiro, né REPOSITORY Vai ser igual de fato Para o novo repositório, né O novo NEW USE CASE Perdão, NEW CAST MEMBER REPOSITORY CAST MEMBER REPOSITORY Ok E esse CAST MEMBER repositório vai precisar de um DB CONTEXT, né Então VAR ARRANGE ARRANGE DB CONTEXT Na verdade esse vai ser do EXT mesmo, né EXT DB CONTEXT, porque ele vai ser executado ali Igual a FIXED.

**[02:28]** CREATE DB CONTEXT Ok, sem passar nada pra ficar, né, pra ele zerar o banco Ok, então Vou pegar aqui, nosso repositório vai receber esse cara Opa, na verdade vai receber O nosso EXT DB CONTEXT EXT DB CONTEXT E o nosso repositório também vai receber Perdão, né E agora então a gente vai criar, na verdade O UNIT OF WORK também vai receber o DB CONTEXT Então VAR UNIT OF WORK E o NEW UNIT OF WORK E também recebe o DB CONTEXT, exatamente isso aqui Só que aí a gente traz o nosso UNIT OF WORK Beleza E agora sim, a gente cria então o nosso USECASE, VAR CREATE Na verdade, guarda o USECASE aqui, né USECASE Igual a NEW CREATE CACHEMEMBER USECASE, esse cara aqui mesmo Só que não precisava vir assim não Não A gente consegue fazer assim Ah, é verdade, é o nome da pastinha Então eu vou ter que Vamos ver o que ele faz aqui, se ele consegue É, ele acaba Trazendo todo mundo aqui Mas não precisaria não Vou fazer somente aqui USECASE e apagar todo esse instante E aqui a gente Coloca o média nesse cara USING A

**[04:08]** USECASE Igual USECASE Igual TOCYCLE .FULLFIX .CATALOGY .APPLICATION USECASE CACHEMEMBER .CREATE CACHEMEMBER Ok Então aqui é o nosso USECASE Ele está reclamando, porque ele precisa receber Primeiro o repositório, que vai ser o nosso repositório E depois o UNIT OF WORK Que vai ser o nosso UNIT OF WORK De fato, ok Então eu venho aqui no nosso USECASE USECASE .HANDLE E aqui, eu vou até dar um INPUT aqui INPUT Igual TOC NEW CREATE CACHEMEMBER INPUT E aqui a gente tem o NOME E o TYPE, então eu vou acabar gerando aqui RANDOM O NOME vai vir no nosso FIXER FIXER.GET VERGE NAME E o nosso TYPE vai vir no FIXER .GET RANDOM CACHEMEMBER TYPE GET RANDOM CACHEMEMBER TYPE Ok, nosso INPUT está aí então Então aqui no nosso HANDLE, a gente passa o INPUT E além do INPUT A gente também passa um CANCELLATION TOKEN CANCELLATION TOKEN NONE OK VAR

**[05:50]** OUTPUT Vai ser igual, eu vou dar um AWAIT aqui então E o que eu preciso fazer aqui Primeiramente a gente vai verificar o OUTPUT OUTPUT OUTPUT. SHOULD NOT BE NULL SHOULD. NOT BE NULL OK Além de não ser nulo, se eu pego aqui também Nosso OUTPUT vai ter o NAME Vai ter o TYPE também NAME. SHOULD BE E aí tem que ser o mesmo INPUT.NAME Beleza INPUT.TYPE Também tem que ser igual o TYPE OK OUTPUT ID SHOULD BE E aqui na verdade o ID acabou criando Randomicamente, então eu vou colocar somente SHOULD SHOULD BE NOT NULL SHOULD BE SHOULD NOT BE INPUT É verdade, não tem NULL no ID Ele não deve ser vazio E também a data é a mesma coisa DATE CREATED DATE na verdade CREATED AT Não pode ser Certo Então NOT BE DEFAULT DATE

**[07:32]** Tudo bem Sobramos que a data é DEFAULT Esse cara é um DATETIME na verdade DATETIME OK, beleza Perfeito, a gente testou o OUTPUT O OUTPUT batendo, tudo certinho Outra coisa que a gente vai fazer também É verificar se salvou no banco Então para verificar se salvou no banco, eu vou criar um novo DBContext var SEARCH DBContext Vai ser igual a NEW FIXTURE . Porém aqui eu passo um TRUE Para ele manter o estado da aplicação OK, e aí esse SEARCH DBContext Eu vou ao BATLAR e busco Os CACHEMEMBERS SHOULD CONTAIN SINGLE Tem que ter um carinha com ID Igual o ID do OUTPUT aqui Na verdade nem precisa Posso vir aqui no CACHEMEMBER E vou dar um list aqui CACHEMEMBER HAS NO TRACKING HAS NO TRACKING Deixa eu trazer o ENTITYFRAME Ah não, pegou já HAS NO TRACKING . TRUE LIST TRUE LIST Beleza, vou dar um AWAIT VAR CACHEMEMBERS Vai ser igual esse cara Beleza E aí então tem que ver CACHEMEMBERS SHOULD SHOULD HAVE COUNTING 1

**[09:14]** CACHEMEMBERS

---

← [Setup para os testes de integração dos UseCases](../m13-infra-castmembers/f336-m13-a20-setup-para-os-testes-de-integracao-dos-usecases.md) · [Teste do GetCastMember](../m13-infra-castmembers/f336-m13-a22-teste-do-getcastmember.md) →
