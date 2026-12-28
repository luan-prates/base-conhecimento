---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 7
titulo: "Testes unitários do use case SaveGenre"
duracao: "05:47"
status: transcrita
conteudo_id: 12012
video_id: "5ea1840e-083e-4f53-94f4-e8fb5494a883"
temas: []
---

# Testes unitários do use case SaveGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Criação das Fixtures para os use cases de Gênero](../m09-agregado-de-genero/f337-m09-a06-criacao-das-fixtures-para-os-use-cases-de-genero.md) · [Implementação do use case SaveGenre](../m09-agregado-de-genero/f337-m09-a08-implementacao-do-use-case-savegenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós iremos criar os testes unitários para o UseCase SaveGenerate. Então vamos lá, nós vamos criar aqui a classe SaveGenerateUseCaseTest. E nós teremos aqui os seguintes cenários, bem semelhantes aos cenários que nós tivemos para o SaveCategory. Nós teremos um cenário em que nós passamos o input válido para o nosso UseCase, portanto essas informações desse input devem ser passadas para o repositório, o repositório de gênero. E nós teremos também um cenário em que nós passamos o input inválido, no nosso caso nós passaremos o name igual a NULL, e nós esperamos que o nosso UseCase lance uma exceção. Então vamos lá, nós vamos primeiro definir aqui a nossa collection, como nós sempre fazemos. Então teremos aqui a nossa collection como sendo o nome da feature, dessa forma nós podemos obter a instância dessa feature a partir do nosso construtor e nós atribuímos essa instância a uma propriedade privada. Nós já vamos colocar aqui a definição dos nossos dois casos de teste, teremos aqui o SaveValidGenerate e o SaveInvalidGenerate. Nós teremos esses dois cenários aqui, serão os dois únicos métodos com os quais nós iremos trabalhar nessa aula. Bom, para o SaveValidGenerate primeiro nós precisamos fazer o Arrange dos nossos testes, nós precisamos criar o input, precisamos criar o mock do nosso repositório e precisamos criar a instância do nosso UseCase, e é isso que nós iremos fazer. Então nós temos aqui o repositório, nós obtemos a parte da nossa feature, nós temos a instanciação do nosso UseCase e nós temos aqui a obtenção

**[01:47]** de um ValidInput. Nós vamos já criar um alias, tá, porque nós sabemos aí o problema de Namespaces que nós temos, os conflitos, então nós vamos colocar aqui um Using, teremos esse alias aqui chamado UseCase, nós teremos DFC, CodeFlix, Catalog, Application, UseCases, e nós teremos aqui January e SaveJanuary. Beleza, nós não temos ainda Namespace porque nós não criamos nenhuma classe nessa Namespace. Agora que nós já temos o nosso Arrange, nós já temos tudo o que nós precisamos para testar, basta nós executarmos a nossa Action, então nós vamos aqui chamar o UseCase e obtermos o Output e atribuirmos esse Output a essa variável aqui dentro, tá. E agora nós vamos fazer o Assert de cada uma das propriedades retornadas e vamos também verificar se o repositório foi chamado corretamente.

**[02:42]** Vamos começar verificando o repositório, né, vamos colocar aqui essa verificação, então o nosso repositório, ele deve ter sido chamado uma vez, para isso nós utilizamos o Received e o método que nós desejamos verificar é o SaveAsync e aqui nós precisamos que tenha sido passado uma entidade de gênero pra dentro desse método e um CancellationToken qualquer, tá. Vamos aqui importar os Usings que nós necessitamos, beleza, e nós vamos também criar um alias aqui para o nosso DomainEntity, então nós vamos referenciar Catalog, DomainEntity, é isso. Agora nós iremos fazer a atribuição, ou a verificação melhor dizendo, de cada uma das propriedades do nosso Output, tá. Começando com as mais simples, nós vamos verificar se o Output, ele é diferente de nulo, depois se o Id é igual ao Id enviado através do nosso Input, a mesma coisa para NameCreatedAtIsActive, o que complica um pouquinho mais são as categorias, mas nós podemos fazer isso de uma forma bem simples da seguinte forma, nós podemos utilizar o BeEquivalentTo, apesar de categorias do nosso Output ser de um tipo diferente de categorias do nosso Input, as propriedades em cada uma dessas classes são as mesmas, então o EndSubstitute, na verdade o FrequentAssertions, ele consegue nos ajudar nessa tarefa, ele verifica cada uma das propriedades de acordo com o nome da propriedade. Beleza, nós já temos aqui o SaveValidGenerate, um caso de teste bem simples, e nós vamos seguir aqui a mesma lógica para o caso em que nós temos um Input inválido, então nós vamos criar aqui o Assert, bem semelhante, a única coisa que nós vamos mudar é que agora nós iremos obter um Input inválido, e para nós relembrarmos,

**[04:28]** esse cara aqui, ele nos entrega um gênero sem o nome, o nome ele está aqui como nulo. Beleza, agora nós vamos fazer a chamada ao nosso UseCase, porém nós sabemos que ele irá lançar uma exceção, ele deve lançar uma exceção, para isso nós encapsulamos ele dentro de uma Action, dessa forma, e assim nós conseguimos verificar se essa Action, ela lança uma exceção, o tipo da exceção e a mensagem dessa exceção da seguinte forma. Como nós temos esse método aqui assíncrono, nós devemos utilizar um Await, e aí nós verificamos que a Action, ela deve lançar uma EmptyValidationException, com a mensagem NameShouldNotBeEmpty, ou No, vamos importar aqui esse cara, e nós também precisamos verificar se o nosso repositório não foi chamado, né, porque se nós temos um Input inválido, nosso repositório não deve ser chamado, então nós vamos ter aqui o Repository, e aí ao invés de nós utilizarmos o Received 1, ou o Received 0, nós utilizamos aqui o DidNotReceive, para ficar mais explícito a nossa intenção, tá, e beleza, nós já temos aqui também o caso de teste para um Input inválido, e dessa forma nós finalizamos o cenário de testes unitários para o UseCase SaveGeneric, eu espero que você esteja gostando, nós nos vemos na nossa próxima aula.

---

← [Criação das Fixtures para os use cases de Gênero](../m09-agregado-de-genero/f337-m09-a06-criacao-das-fixtures-para-os-use-cases-de-genero.md) · [Implementação do use case SaveGenre](../m09-agregado-de-genero/f337-m09-a08-implementacao-do-use-case-savegenre.md) →
