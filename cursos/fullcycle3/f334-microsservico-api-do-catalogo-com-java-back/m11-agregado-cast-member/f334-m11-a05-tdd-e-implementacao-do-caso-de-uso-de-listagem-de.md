---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado Cast Member"
aula: 5
titulo: "TDD e implementação do caso de uso de listagem de cast member"
duracao: "04:26"
status: transcrita
conteudo_id: 12423
video_id: "879a6432-739a-4010-9657-0f407d18283b"
temas: []
---

# TDD e implementação do caso de uso de listagem de cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado Cast Member](f334-m11-agregado-cast-member.md)

← [TDD e implementação do caso de uso de persistência de cast member](../m11-agregado-cast-member/f334-m11-a04-tdd-e-implementacao-do-caso-de-uso-de.md) · [TDD e implementação do caso de uso de delete de cast member](../m11-agregado-cast-member/f334-m11-a06-tdd-e-implementacao-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Bom, com o caso de save criado, vamos agora fazer a parte da listagem de cast member. Então, vamos lá. Vamos começar com o TDD, da mesma forma como fizemos para a persistência. Então, vamos aqui no test, alt insert, pacote novo, só que embaixo ali do cast member, não do save, que é o list. E nesse cara, eu vou copiar o list do category que vai ser a mesma coisa então list cast member use case test aqui é list cast member que ainda não existe e aqui é Cast Member Gateway.

**[00:48]** Então, given that the query when called list Cast Members should return it. Aqui ao invés de cast members vai ser, ao invés de cartas agora vai ser members, cast members, cast members, gabriel wesley, expected items, list, cast members, list castMembersOutput.from expectedPage, perPageTerms aqui, a gente não precisa mexer em nada, castMemberFindAll vai retornar e ele vai verificar que é esse mesmo valor.

**[01:37]** Então, beleza, a gente só tem um testezinho aqui, que realmente é bastante simples. Vamos lá criar agora a implementação. realmente é bastante simples, vamos lá criar agora a implementação. Então, outInsert, pacote, list, outInsert, vou só copiar o nome do caso de uso aqui, outInsert, java.class, show de bola. Ele tem de useCase, ele recebe o castMembersSearchQuery e retorna uma lista de CastMembers, uma lista não, retorna um pagination de CastMembers. Estou de bola. A gente vai receber aqui o PrivateFinalCastMembersGateway e colocar esse cara no construtor e validar que esse cara não é nudo beleza então aqui a gente vai a query a gente vai basicamente chamar de disqsmember.findall passando a query e aí mapeando para retornar isso aqui resposta e aí esse cara ainda não existe vai criar vamos criar aqui um record class que ele vai conter basicamente tudo que tem aqui mesmo. Vamos colocar tudo que tem aqui mesmo, end troca por vírgula, show de bola. E aí vai ser basicamente list output 2.2.from e vamos criar esse método helper que retorna new aqui passando castmember.id, castmember.name, castmember.type,

**[03:33]** castmember.createdAt e castmember.updatedAt. A única coisa, uma das coisas que a gente pode pôr aqui é o seguinte que a gente pode colocar aqui é o seguinte a gente pode mudar esse cara ao invés de coisa pra string e... se bem que não, vamos deixar assim mesmo a gente mudaria isso depois numa camada de apresentação então list cast members output, tem que mudar esse retorno aqui aqui tá beleza aqui tá beleza Output, tem que mudar esse retorno aqui. Aqui está beleza. E aqui é o Cast Members Search query. Vamos rodar esse teste. E está passando com sucesso.

**[04:21]** Bem simples, mas não tem muito segredo. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [TDD e implementação do caso de uso de persistência de cast member](../m11-agregado-cast-member/f334-m11-a04-tdd-e-implementacao-do-caso-de-uso-de.md) · [TDD e implementação do caso de uso de delete de cast member](../m11-agregado-cast-member/f334-m11-a06-tdd-e-implementacao-do-caso-de-uso-de-delete-de.md) →
