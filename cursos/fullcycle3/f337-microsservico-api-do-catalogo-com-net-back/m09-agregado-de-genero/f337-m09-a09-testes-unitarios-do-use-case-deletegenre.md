---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 9
titulo: "Testes unitários do use case DeleteGenre"
duracao: "04:36"
status: transcrita
conteudo_id: 12014
video_id: "c8eb0cbd-8088-4133-9868-5a2ffeb55fee"
temas: []
---

# Testes unitários do use case DeleteGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Implementação do use case SaveGenre](../m09-agregado-de-genero/f337-m09-a08-implementacao-do-use-case-savegenre.md) · [Implementação do use case DeleteGenre](../m09-agregado-de-genero/f337-m09-a10-implementacao-do-use-case-deletegenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós iremos criar a classe de testes unitários para o UseCaseDeleteGenry, que é o UseCase mais simples que nós temos. A ideia desse UseCase é que ele receba o ID do gênero que precisa ser excluído e simplesmente envie esse ID para o repositório que fará a exclusão do documento lá no Elasticsearch e o nosso UseCase já retorna para o cliente, para quem está chamando, sem nenhum valor específico, vai retornar simplesmente uma task sem nenhuma informação adicional. Então vamos lá, nós vamos adicionar uma nova classe aqui na pasta DeleteGenry, essa classe será chamada de DeleteGenryUseCaseTest, seguindo o mesmo padrão que nós temos seguido até aqui, nós iremos referenciar aqui a collection, a qual esse teste faz parte, nós não vamos criar uma feature específica para DeleteGenry porque é bem simples esse cenário, nós não precisamos, nós podemos utilizar aqui a nossa FeatureBase, e é por isso inclusive que nós colocamos uma collection definition para essa feature.

**[01:06]** Dessa forma nós já conseguimos obter uma instância dessa feature através do construtor, então aqui está, já temos a instância da feature, e nós teremos aqui um único método, teremos um método que será assíncrono, chamado DeleteGenry, beleza, nós vamos colocar o FactoryUtility como nós sempre fazemos para identificar melhor aqui na nossa janela de teste Explorer, beleza, e nós iremos trabalhar aqui agora no Arrangement, nós vamos criar as instâncias que nós precisamos criar para nós executarmos os nossos testes, e a primeira delas é o nosso repositório que nós obtemos a partir da nossa fixture, vamos lá, fixture.getMockRepository, agora nós vamos criar uma instância do useCase, vamos lá, useCase vai ser igual a new DeleteGenry, vai ser o nome do nosso useCase, e nós vamos passar o próprio repositório para esse useCase, tá, nós vamos ter um problema aqui, nós podemos ver que tem uma mensagem de erro dizendo que era esperado o tipo, o typeName, porém nós passamos uma namespace, e a namespace é a namespace dessa própria classe, né, DeleteGenry, então nós vamos precisar criar um alias aqui, vamos aqui definir um alias chamado useCase, vai ser igual a fcCodeFlixCatalog.application.useCases.genry.DeleteGenry, beleza, agora nós vamos referenciar esse useCase aqui, e por fim, nós vamos criar uma instância do nosso input, nós estamos esperando simplesmente o ID, porém nós sempre encapsulamos, seja lá qual a informação que o usuário está enviando, ou seja lá

**[02:49]** qual a informação que nós estamos recebendo no useCase dentro de uma classe ou de um record que nós chamamos de input, então nós teremos aqui, input igual a new useCase.DeleteGenry.input, e nós vamos passar aqui um guide qualquer, um new guide. Agora que nós já temos essas três instâncias, nós conseguimos fazer a chamada do método handle e testar se está funcionando corretamente. Nós vamos aqui colocar um await useCase handle, passando o input e o cancelation token, vou colocar aqui 9, e o que nós esperamos que aconteça após a chamada desse useCase? Nós esperamos que o nosso repositório, ele tenha uma chamada para o método deleteAsync com esse ID que nós criamos aqui e passamos para dentro do deleteGenry.input, então nós vamos testar justamente isso, nós vamos dar um await aqui, porque o método deleteAsync é o método assíncrono repository.receive, nós esperamos que o repositório tenha sido chamado uma única vez, e o método que nós esperamos que tenha sido chamado é o deleteAsync, nós vamos passar aqui o input.id, que é justamente o que nós esperamos que tenha sido passado para o usuário, nós vamos passar aqui arg.nCancelationToken, porque não nos interessa aqui qual cancelation token que está sendo enviado, beleza, deixa eu só remover aqui os usings que nós não precisamos, perfeito, nós vamos ter esses erros aqui

**[04:29]** porque não criamos essas classes, mas nós faremos isso na nossa próxima aula. Eu espero que você esteja gostando, nós nos vemos na nossa próxima aula.

---

← [Implementação do use case SaveGenre](../m09-agregado-de-genero/f337-m09-a08-implementacao-do-use-case-savegenre.md) · [Implementação do use case DeleteGenre](../m09-agregado-de-genero/f337-m09-a10-implementacao-do-use-case-deletegenre.md) →
