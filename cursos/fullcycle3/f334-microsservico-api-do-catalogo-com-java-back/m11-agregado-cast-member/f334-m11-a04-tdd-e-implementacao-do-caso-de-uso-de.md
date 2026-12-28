---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado Cast Member"
aula: 4
titulo: "TDD e implementação do caso de uso de persistência de cast member"
duracao: "07:22"
status: transcrita
conteudo_id: 12422
video_id: "47b249fd-16ef-483e-82d6-e83bdd882c16"
temas: []
---

# TDD e implementação do caso de uso de persistência de cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado Cast Member](f334-m11-agregado-cast-member.md)

← [Criando a interface do gateway de cast member](../m11-agregado-cast-member/f334-m11-a03-criando-a-interface-do-gateway-de-cast-member.md) · [TDD e implementação do caso de uso de listagem de cast member](../m11-agregado-cast-member/f334-m11-a05-tdd-e-implementacao-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Bom, agora que a gente tem o nosso domain, as nossas entidades prontas, o agregado pronto, vamos fazer o caso de uso, vamos começar com o TDD do caso de uso de criar um Cast Member. Então vamos lá. Vamos entrar aqui dentro de Application, o módulo Application, Search, Test, e aí aqui vamos adicionar um package novo chamado castMember dentro dele a gente vai colocar um package novo chamado save e aí a gente até pode ver o save do category e colar aqui porque não vai ser muito diferente cast member use case test a diferença aqui, saveCategory não é saveCategory, é saveCastMemberUseCase aqui é CastMemberGateway, aqui também CastMemberGateway Então, given a valid cast member, when call saved should persist.

**[01:07]** Ah, a gente não criou ainda os fixtures de cast member, né? Então, vamos criar os fixtures de cast member, mas ao invés de criar na mão, eu vou lá e vou copiar os fixtures de cast member que a gente já tinha criado para o admin agora vou voltar aqui temos aqui o nosso de categorias e vou colar aqui embaixo o admin vai importar cast member vai importar o cast member type a diferença aqui é que agora a gente tem o with aqui a gente tem que usar o with então é Wesley full cycle, Gabriel fullcycle, ator, precisa do id também, então o id.undonstring.src, ator, instantutilsnow instant-outils.now copiar esse cara aqui, colar aqui embaixo e copiar esses outros e colar... opa... aqui show de bola então já temos o fixture aqui, então ó, ei... deixa eu até... deixa eu fazer... não, vou fazer um por um vai a member fixture castMembers gabriel então quando vier o save do gabriel eu vou retornar o primeiro argumento o mocking padrão useCase a member e deve passar recebendo um member, tá certo. Given null, cast member, when called save, should return error.

**[02:51]** Então, cast member, a member, a member cannot be null, a member aqui e aqui esse cara, beleza. Given invalid ID, when when call saved should return error expected count id aqui vai ser a member a member a member aqui cast member vai tá vazio, ele vai ser aqui, cast member type ator e não tem esse cara. Então show de bola, ele vai passar lá e vai dar isso mesmo, give and invalid name when calls, deixa eu copiar isso aqui, daí a gente passa pra cá, aqui eu vou colocar 1, 2, 3, não vai fazer diferença e aqui eu vou colocar vazio então name should not be empty show de bola então estamos com o tdd pronto três minutinhos de aula vamos fazer tudo em uma aula só então vamos agora aqui no main, no pac submodule application, search main java, então nos pacotes principais aqui do módulo application, alt insert, package novo chamado cast member.

**[04:16]** E aqui alt insert de novo, pacote novo, save. Pra ficar bem igual a categoria aqui. E aí vamos colocar então esse... Criar essa classe... Save cast member, extends, use case que recebe cast member e retorna cast member. Então show de bola. Bem no padrãozinho aqui que a gente tem de categoria tá bom sem muito mimimi então é isso final cast member a member a gente vai ter aqui private final cast member gateway e aí vamos é fazer aquilo que a gente já sabe né, objects.requiresNull e show de bola agora vamos lá if a member igual a igual a nulo a gente já vai retornar não, a gente vai dar um throw throw a gente já vai retornar não, a gente vai dar um throw throw notification exception ponto withError a member cannot be new throw ah tá, ele tá esperando um new error.

**[05:47]** Beleza, deixa eu saber se é esse cannot be known, então é essa mensagem mesmo. Depois notification.create, final var notification e ai a gente vai amember.validate notification e ai nós vamos verificar se tem erro hasErrors throw notification reception pro notificationReception.withNotification.errors e do contrário, a gente vai chamar disso .customer.saveAMember show de bola é, ah na verdade realmente a gente pode fazer essa outra maneira mais interessante o throw new, ao invés de passar getError, a gente pode aqui ó invalid castMember e aí, pum show de bola vamos lá nos nossos testes vamos executar todos os testes de save cast member e todos os testes passaram, então todos estão sendo salvos perfeitamente

---

← [Criando a interface do gateway de cast member](../m11-agregado-cast-member/f334-m11-a03-criando-a-interface-do-gateway-de-cast-member.md) · [TDD e implementação do caso de uso de listagem de cast member](../m11-agregado-cast-member/f334-m11-a05-tdd-e-implementacao-do-caso-de-uso-de-listagem-de.md) →
