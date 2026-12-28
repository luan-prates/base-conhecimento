---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 15
titulo: "Implementando o método findall do gateway de castmember"
duracao: "04:43"
status: transcrita
conteudo_id: 9122
video_id: "5d3a5289-e167-4141-9fd3-0fe28ebae017"
temas: []
---

# Implementando o método findall do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Testes integrados do método findall do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a14-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Injetando a implementação do gateway nos casos de uso](../m18-infrastructure-cast-member/f330-m18-a16-injetando-a-implementacao-do-gateway-nos-casos-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do find-all que a gente andou fazendo no TDD nas últimas aulas. Então bora, eu tô aqui no meu CastMemberMySQLGateway, a gente tem aqui o return null, mas a gente vai deixar ele lá embaixo e vamos começar a atuar aqui em cima. Primeiro de tudo, vamos criar o PageRequestOf. Já estamos carecas de saber esse cara aqui, também é receitinha de bolo. Então, aquery.get.page, aquery.perPage, e aí a gente vai gerar uma instância de sort aqui. Então, sort.direction.fromString, aquery.direction, e aí depois aquery.sort. Legal.

**[00:56]** Então já temos a nossa paginação aqui, agora a gente precisa criar o nosso specification, então optional.of NudableAquery.terms, e aí vamos filtrar, str, str.isBlank, a gente não quer um blank, e aí se não for um blank, a gente vai chamar assembleSpecificationOrElseNull. E aí esse cara é o FinalWareClause. Vamos criar aqui o nosso specification, opa, ele retorna um specification de CastMemberAtapearRepository.

**[01:48]** FinalStringTerms, e aí a gente vai dar um return aqui, do nosso querido specification, utils.likePropNameNewTerms. Belezinha. Agora a gente vai chamar, ele diz, CastMemberRepositoryFindAll, passando o WareClause do specification.ware, pra ele encapsular aqui o nosso querido Ware que pode ser nullable, então ele faz um simples SmartCast, mas nem precisarmos passar ele, deixa eu ver aqui, no fim a gente nem precisa passar ele, porque o que ele faz é retornar null de qualquer forma, então vamos entregar o ware direto, e depois o page.

**[02:48]** Então, FinalWarePageResult, legal. Agora a gente sabe que a gente precisa retornar um pagination, então a gente vai ter que converter o PageResult para o nosso pagination. Então, getNumber, PageResult.getSize, PageResult.getTotalElement, PageResult.mapToAggregate.toList, show de bola. Então essa é a implementação, vamos rodar todos os testezinhos aqui da nossa classe, o GatewayTest, pra garantir que todos estão passando corretamente, e já com a implementação aqui do nosso FindAll, o método mais complexo do nosso Gateway.

**[03:46]** Beleza, um aqui quebrou, que é o do pagination quebrou, vamos dar uma olhada, expected toButWasFive, cadê? Total. Ah, eu mexi no cara errado, então o ItemsCount que é esse aqui, que deveria ser 2, 2 e 1, e esse aqui 5, 5 e 5, beleza. Vamos executar novamente. Show de bola, então todos os nossos testes passaram, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do método findall do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a14-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Injetando a implementação do gateway nos casos de uso](../m18-infrastructure-cast-member/f330-m18-a16-injetando-a-implementacao-do-gateway-nos-casos-de.md) →
