---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Teste de integração usecase CastMember"
aula: 4
titulo: "Testes integrados do caso de uso de atualização de castmember"
duracao: "06:44"
status: transcrita
conteudo_id: 9241
video_id: "0c240acd-af80-41ec-978c-427bf2a548a7"
temas: []
---

# Testes integrados do caso de uso de atualização de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Teste de integração usecase CastMember](f330-m19-teste-de-integracao-usecase-castmember.md)

← [Testes integrados do caso de uso de delete de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a03-testes-integrados-do-caso-de-uso-de-delete-de.md) · [Testes integrados do caso de uso de listagem de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a05-testes-integrados-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje vamos fazer o teste integrado do caso de uso de atualizar um CastMember. Então, bora lá! Assim como os outros, a gente vai começar criando uma pastinha aqui chamada Update. Vamos até aqui em cima e copiar a classe de teste unitário. Vou trazer aqui para baixo, mudar o sufixo para IT, Integration Test, vou remover este cara e vou anotar aqui como Integration Test. Legal, esse cara a gente vai injetar, vamos injetar o nosso caso de uso, vamos dar um spybin na nossa interface para que o Spring injete a interface, injete a implementação do Gateway juntamente, fazendo um spy do Mockito nela e vamos também precisar do CastMemberRepository aqui, que ele vai nos ajudar a criar alguns mocks e verificar algumas informações do banco de dados.

**[01:11]** Beleza, então, Given a valid command, when calls looped, the CastMember should return its identifier. Ok, então, vamos importar o fixture aqui, beleza, então a gente criou um CastMember aqui, só que ele ainda não está persistido no banco, então vamos persisti-lo, repository.saveandflush CastMember.a member. Tá, então, beleza, criamos aqui um CastMember persistido no banco, instanciamos o comando com os novos valores, né, então antes era Vindicial e aí vai vir para um nome aleatório e antes era diretor vai se tornar ator.

**[02:02]** Aqui não precisamos mais deste mock e este aqui também não precisamos mais. Beleza, vamos executar aqui a chamada do useCase passando o nosso comando, verificar, verificar, verificar o findByAd uma única vez, né, então aqui a gente pode usar um N para garantir que foi uma única vez mesmo, e este cara aqui a gente não vai precisar mais, ele vai ser um N também, mas a gente vai precisar sim dos assertions dele, então vamos lá, vamos ir até o banco de dados, findById, expectedId.getValue.get finalVar actualMember, só que na verdade, actualPersistedMember, era mais ou menos esse padrão que a gente estava usando, então a partir deste actualPersistedMember a gente vai fazer essas verificações aqui.

**[03:09]** Então o id, vamos dar um bypass também, porque não precisa, a gente já está buscando por id, vamos começar com o name, agora vamos para o type, gente, type, agora vamos para o createdAt, então aMember, que é o membro atual que a gente criou lá em cima, getCreatedAt, e agora vamos para o assertedTrue, getUpdatedAt is before actualPersisted.getUpdatedAt, ou seja, depois que ele foi para o caso de uso, a gente espera que a data de atualização não tenha sido alterada para uma data futura, beleza.

**[04:12]** E aqui, neste update, a gente vai usar um simples N, para garantir que só foi chamado uma única vez também o update, uma única vez o findById, excelente. Bom, próximo cenário que a gente vai corrigir, given a, não né, uninvalidId, invalidName, então, isso aqui a gente não precisa mais, esse mock a gente não precisa mais, aqui a gente precisa de fato persistir este cara, então, aMember, beleza, vamos criar o comando, vamos chamar, e aí vai retornar o erro aqui, e não vai ter chamado nenhuma única vez, e o findById vai ter chamado uma única vez, ok, given, uninvalidType, whenCalledUpdate, beleza, então aqui é a mesma coisa, então deixa eu trazer o saveAndFlush, beleza, a gente não precisa mais mockar o find, N, e N aqui também, show de bola, given, uninvalidId, whenCalledUpdateCastMember, shouldRowsNotFound, ah tá, então aqui é um cenário onde o membro não foi persistido no banco, então não tem ninguém no banco, então ele vai retornar int aqui, a gente também não precisa desse mock, porque a gente não tá persistindo ninguém, e é isso aqui que a gente vai, excelente, bom, é isso, vamos rodar aqui a nossa classe

**[06:01]** de teste, pra ver se tudo tá passando corretamente, queridinhos, queridinhos, legal, legal, legal, então, todos os nossos testes passaram corretamente, podemos ver aqui as queries que foram executadas, e show de bola, bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de delete de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a03-testes-integrados-do-caso-de-uso-de-delete-de.md) · [Testes integrados do caso de uso de listagem de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a05-testes-integrados-do-caso-de-uso-de-listagem-de.md) →
