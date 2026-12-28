---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Membros de Elenco"
aula: 4
titulo: "Implementação do SaveCastMember"
duracao: "05:51"
status: transcrita
conteudo_id: 12700
video_id: "0cc0874e-85cb-456e-80fc-f234370b9c45"
temas: []
---

# Implementação do SaveCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Membros de Elenco](f337-m15-gateway-de-membros-de-elenco.md)

← [Testes de Integração do SaveCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a03-testes-de-integracao-do-savecastmember.md) · [Testes de Integração do DeleteCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a05-testes-de-integracao-do-deletecastmember.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e agora nós iremos implementar o nosso repositório, iremos focar nessa aula na implementação do Save Async. Primeiro nós iremos aqui dentro do nosso projeto mesmo de infraestrutura.data.es, nós iremos criar o nosso model, nós teremos aqui a classe CastMemberModel e nós teremos a seguinte implementação. Primeiro nós vamos ter aqui todas as propriedades públicas, não precisamos de ter esse encapsulamento nessa classe, é uma classe simplesmente de DTO, de transferência de dados, nós teremos aqui também dois métodos. Um método é para transformar uma instância de CastMemberModel em uma instância de CastMember lá do nosso domínio. Então nós vamos criar aqui um newEntity e nós teremos a instanciação desse CastMember, onde nós informamos o id, o name, o type, e o createdAt, beleza? Deixa eu só ajustar aqui, tem mais espaço do que deveria, agora sim tudo certo e teremos também um método estático, um método estático para dada uma entidade a gente consiga transformar numa instância de CastMemberModel, então vamos aqui colocar um static, CastMember fromEntity, nós iremos aqui retornar um CastMemberModel fromEntity, onde nós teremos aqui um CastMember, beleza? E nós teremos a instanciação, a instanciação desse CastMemberModel. Vamos criar aqui, acho que não precisamos, não precisamos

**[01:43]** na verdade desse construtor, se nós precisarmos em um momento futuro a gente pode, pode definir esse construtor, mas por enquanto eu vou setar aqui a propriedade, a propriedade mesmo dessa forma, o id vai ser igual a CastMember.id name vai ser igual a CastMember.name, type igual a CastMember.type e por fim createdAt igual a CastMember.createdAt, beleza? Já temos aqui o nosso modelo, agora em repositórios nós criaremos uma nova classe que será a classe CastMemberRepository, beleza? E aqui nós precisamos primeiro corrigir o nome da classe, que foi criada com o nome CastMember, beleza?

**[02:36]** Nós vamos implementar a CastMemberRepository, vamos utilizar essa implementação aqui, nós vamos precisar do nosso Elastic Client, então vamos definir ele dessa forma, será um private read-only Elastic Client, vamos importar aqui os usings, vamos inicializar este campo através do construtor. E nós vamos implementar o SaveAsync, que é um método extremamente simples. Primeiro nós precisamos do nosso model, uma vez que nós estamos recebendo uma entidade, então nós vamos converter essa entidade no nosso model e para isso nós vamos utilizar aquele método que nós acabamos de criar, que é o CastMemoryModel.fromEntity, beleza? E agora nós vamos utilizar aqui um await, nós precisamos definir esse método como sendo um método assíncrono, beleza?

**[03:30]** await, vamos chamar aqui o nosso client e vamos indexar este documento, então vamos passar aqui model e vamos passar o nosso CancellationToken, beleza? Para nós executarmos os nossos testes, nós vamos precisar aqui, se eu não me engano, fazer um ajuste aqui no nosso ServiceRegistrationExtensions, isso, nós precisamos definir o default mapping para este CastMemoryModel, então nós vamos dizer que sempre que nós estivermos trabalhando com CastMemoryModel, nós estamos utilizando o índice de CastMemory e que a propriedade que é o ID desse documento é a propriedade ID, da mesma forma como nós fizemos para as outras entidades. Nós precisamos aqui, claro, de colocar a injeção de dependência, de adicionar o nosso iCastMemoryRepository, beleza? E agora nós vamos executar os nossos testes para verificar se o SaveCastMemory está funcionando. Vamos até o CastMemoryTestFich, vamos importar este CastMemoryModel que nós criamos, beleza? Nós não temos este DeleteCastMemoryIndex, vamos verificar o porquê daqui a pouco, vou deixar aqui, vamos até o SaveCastMemory, aqui nós vamos importar também o CastMemoryModel, beleza? Vamos até o nosso Shared, e aqui nós vamos importar novamente este cara, este CastMemoryModel, beleza? Vamos aqui até o ElasticSearchExtensions e nós temos o DeleteCastMemoryIndex, vamos corrigir

**[05:13]** aqui o nome, beleza? Eu tinha colocado o nome errado, o nome incorreto, e agora sim, nós já não temos mais nenhum erro, né? Eu já estou aqui com os containers necessários para a execução desses testes de integração rodando, portanto, eu vou simplesmente colocar aqui para rodar, e nós vamos verificar se eles vão ser executados com sucesso, tá? Os testes de integração demoram um pouquinho mais do que os testes unitários, porém, menos do que os testes end-to-end, beleza? Podemos verificar aqui que todos os testes foram executados com sucesso, tá? Então, o nosso SaveCastMemory está funcionando da forma como nós esperamos. Eu espero que você esteja gostando, e nós nos vemos na nossa próxima aula.

---

← [Testes de Integração do SaveCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a03-testes-de-integracao-do-savecastmember.md) · [Testes de Integração do DeleteCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a05-testes-de-integracao-do-deletecastmember.md) →
