---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Teste de integração usecase CastMember"
aula: 1
titulo: "Testes integrados do caso de uso de criação de castmember"
duracao: "06:14"
status: transcrita
conteudo_id: 9238
video_id: "6c9f0100-7e8f-4105-829c-cc4edec140c1"
temas: []
---

# Testes integrados do caso de uso de criação de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Teste de integração usecase CastMember](f330-m19-teste-de-integracao-usecase-castmember.md)

← [Injetando a implementação do gateway nos casos de uso](../m18-infrastructure-cast-member/f330-m18-a16-injetando-a-implementacao-do-gateway-nos-casos-de.md) · [Testes integrados do caso de uso de get de castmember por id](../m19-teste-de-integracao-usecase-castmember/f330-m19-a02-testes-integrados-do-caso-de-uso-de-get-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e a mais um módulo, então estamos começando aqui o módulo onde vamos fazer os testes integrados para a nossa camada de application. Então bora lá, apenas recordando, os testes integrados são os testes que a gente sobe, depende de um framework e consequentemente a gente vai testar também mais de uma camadinha aqui. Então dentro de infrastructure, que é onde temos framework, já temos uma pastinha aqui de end-to-end, da própria infrastructure e de application, então aqui a gente já tem um teste integrado dos casos de uso de gênero e de categoria.

**[00:48]** Então a gente vai começar o de Cast Member, então vamos lá, criar um packagezinho aqui, Cast Member, e aí é o seguinte, eu vou fazer, basicamente eu vou copiar o teste do create aqui e vou passar pra cá, deixa eu até criar outra pasta, create, só que eu vou passar e aí a gente vai, vamos juntos refatorar pra que ela seja um teste de integração. Inclusive o sufixo final não vai ser teste, vai ser IT, Integration Test, pra diferenciar justamente as classes, então é igual fizemos aqui, por exemplo, nesse aqui.

**[01:36]** Então a gente vai precisar disso aqui também, deixa eu colapsar pra gente focar no centro da tela. Vamos tirar este cara, vamos importar a notation, esses caras aqui, a gente, ao invés de criar na mão com mocks, a gente vai simplesmente injetar o contexto do Spring vai nos prover, então esse aqui vai ser um SpyBean, esse aqui vai ser um AutoIrid, e aí aqui a gente nem precisa mais lidar com o default direto, a gente pode implementar a interface, trazer a interface mesmo por debaixo dos panos que o Spring resolver e a gente vai testar aqui.

**[02:25]** E também vamos precisar do Gateway, então deixa eu trazer aqui, Cast Member, do Repository, então AutoIrid pro Repository. Beleza, então vamos lá, given a command, when calls create, Cast Member should return it. Tá, expected name, vamos trazer o fixture aqui, aqui a gente também tem fixture, a command, aqui a gente não vai mockar mais, a gente vai deixar doer, vamos deixar doer, e aí aqui a gente não precisa mais fazer o assert com base no verify, a gente vai ter um verify sim, só que na verdade o que a gente quer é buscar no banco, então dis.repository.findById actualoutput.id.get, então findByActualMember, deixa eu ser um pouco mais syntax sugar.

**[03:38]** Beleza, agora como membro a gente vai fazer estes asserts aqui, assertions, asserts equals, o id nem precisa, porque a gente já está fazendo o findById aqui, então não faz muito sentido, até poderia colocar, mas não faz muito sentido, é uma validação a mais, então actualMember.getName, expectedType, actualMember.getType, assertNotNull, actualMember.getCreatedYet, actualMember.getUpdatedYet, e estes dois caras eles são iguais, porque a gente não fez nenhuma atualização, então estes dois caras deveriam ser iguais.

**[04:40]** E aqui a gente só quer verificar que este cara só foi passado uma única vez pelo gateway, então verify, por padrão ele já tem o times one, então a gente acerta que o castedMemberGate foi chamado apenas uma única vez, bacana. Vamos fazer agora por debaixo, então given a invalid name when calls create, ok, então este aqui é um cenário infeliz, este aqui a gente nem precisa arrumar nada, given a invalid type when calls create, beleza, este aqui também é um cenário infeliz e a gente também não precisa arrumar nada nele. Então é basicamente isso, vamos executar a nossa classe de testes integrados aqui, o primeiro teste ele deveria persistir uma informação, e a gente está verificando com base no repositório, indo até o banco para verificar se foi persistido mesmo, e os outros dois cenários são cenários infelizes.

**[05:42]** Então, por ser um teste integrado ele demora um pouco mais, só que o teste todos eles passaram corretamente, se a gente pôr o mouse aqui no primeiro teste, que é o de criar com sucesso, a gente vai ver que tem aqui, o Hibernate até colocou aqui umas queries, então insert, select, o que mostra que de fato foi integrado. Bacana, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Injetando a implementação do gateway nos casos de uso](../m18-infrastructure-cast-member/f330-m18-a16-injetando-a-implementacao-do-gateway-nos-casos-de.md) · [Testes integrados do caso de uso de get de castmember por id](../m19-teste-de-integracao-usecase-castmember/f330-m19-a02-testes-integrados-do-caso-de-uso-de-get-de.md) →
