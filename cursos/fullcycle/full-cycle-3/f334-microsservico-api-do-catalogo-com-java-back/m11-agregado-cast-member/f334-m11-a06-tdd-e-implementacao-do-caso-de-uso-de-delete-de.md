---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado Cast Member"
aula: 6
titulo: "TDD e implementação do caso de uso de delete de cast member"
duracao: "02:12"
status: transcrita
conteudo_id: 12424
video_id: "60e7784d-f3ba-4493-9bc1-0429df7b05aa"
temas: []
---

# TDD e implementação do caso de uso de delete de cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado Cast Member](f334-m11-agregado-cast-member.md)

← [TDD e implementação do caso de uso de listagem de cast member](../m11-agregado-cast-member/f334-m11-a05-tdd-e-implementacao-do-caso-de-uso-de-listagem-de.md) · [Configurando os beans dos usecases de cast member com gateway em memória](../m11-agregado-cast-member/f334-m11-a07-configurando-os-beans-dos-usecases-de-cast-member.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam todos muito bem-vindos a mais uma aula. E bom, dando continuidade aos casos de uso aqui do Cast Member, vamos fazer o Delete agora. Então, vamos lá. Igual a gente fez para os outros, vamos ali para o Cast Member, vamos criar um novo pacotezinho aqui chamado Delete. Vou copiar o Delete do Category aqui mesmo na caruda, porque, porque novamente não tem muito segredo castMember deleteCastMemberUseCase e beleza, a gente vai mudar aqui que o caso de uso é o deleteCastMember que não existe ainda aqui é castMemberGateway e aqui também é cast member gateway given value de id, when called delete, should be ok então vamos colocar aqui um cast member, é real né, então aqui ó, aulas, cast member, delete given value de id, when called delete, should be ok, aqui é a mesma coisa ali um textinho bem dummy mesmo, não tem muito segredo. Agora vamos lá para a implementação, castMember, adicionar um pacote novo aqui, delete, e vamos lá, então, outInsert, castMember, deixa eu copiar aqui, delete castMember, outInsert, delete castMMember extends unit useCase que recebe uma string id private final castMemberGateway private final esse cara aqui a gente sabe que ele não é nulo, e aí final aqui e basicamente

**[01:48]** diz .castmembergateway.deletebyid e deixa eu só verificar aqui também, ah tá, tem a nossa verificaçãozinha, se for nulo não faz nada, show de bola, Então vamos rodar aqui os testezinhos do caso de uso de DeleteById. E show de bola! Estão passando também.

---

← [TDD e implementação do caso de uso de listagem de cast member](../m11-agregado-cast-member/f334-m11-a05-tdd-e-implementacao-do-caso-de-uso-de-listagem-de.md) · [Configurando os beans dos usecases de cast member com gateway em memória](../m11-agregado-cast-member/f334-m11-a07-configurando-os-beans-dos-usecases-de-cast-member.md) →
