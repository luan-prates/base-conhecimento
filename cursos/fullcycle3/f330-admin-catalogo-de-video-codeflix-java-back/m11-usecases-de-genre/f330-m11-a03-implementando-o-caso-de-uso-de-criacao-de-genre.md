---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 3
titulo: "Implementando o caso de uso de criação de genre"
duracao: "18:26"
status: transcrita
conteudo_id: 8702
video_id: "6601e8a7-c417-4a80-88ca-bb07d9cc83af"
temas: []
---

# Implementando o caso de uso de criação de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Testes unitários do caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a02-testes-unitarios-do-caso-de-uso-de-criacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá! Sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai criar a implementação do nosso queridinho caso de uso de create-genre. Então, vamos lá. Eu vou expandir aqui a aba de project. Eu vou fechar esse nosso teste por hora. Vou fechar esse cara aqui também, vou fechar esse cara aqui também. Vou expandir aqui o application-search-main-java e o package principal. Eu vou criar um novo package chamado genre. Então, dentro desse cara, quem que a gente vai criar? Vou criar um outro package que é o create. Então, vamos deixar ele organizadinho igual o de categoria. Agora sim a gente vai criar. Vamos começar criando o comando.

**[00:45]** Então, create-genre-command, beleza? Esse nosso comando é um record e ele recebe aqui uma string name. Ele vai receber um boolean isActive ou isActive. Vamos ver como é que está o de categoria para manter o mesmo padrão aqui. IsActive, beleza? Deixa eu quebrar uma linha para ficar fácil para vocês enxergarem melhor. E o último parâmetro vai ser uma lista de string que serão as categories. Legal, ficou de bola. E aí a gente vai ter um factory method, um método estático para criar o nosso create-genre-command chamado if.

**[01:38]** E recebe então string aName, pode ser um booleano maiúsculo, então isActive. E recebe o final list de string, vou quebrar uma linha também para vocês enxergarem melhor, chamado categories. Beleza, e aí retorna um new create passando aName. A gente vai verificar isActive diferente de nulo, isActive, dois pontos true e categories. Beleza. Basicamente, porque a gente pode receber, pode não vir esse cara presente ali no nosso entry point.

**[02:32]** O front-end pode omitir esse cara, pensando como se fosse sempre nulo para o padrão. Só que o boolean, a classe primitiva, não aceita nulo, então é importante a gente fazer essa checagem. Se for diferente de nulo, usa o valor, se não, usa true como ativo padrão. Bacana. Agora a gente vai criar o output. Então o output vai ser muito parecido com esse cara aqui. Vamos até fazer o seguinte. Vou copiar o nome aqui para facilitar. Ou melhor, vamos copiar a classe inteira aqui para facilitar. createCategoryOutput vai ser createGeneraOutput. Legal, então ele já mudou e aqui vai ser genera em vez de category.

**[03:21]** Deixa eu colar isso aqui para a gente enxergar melhor. .getId, .getValue, beleza. E recebendo um id, retorno esse cara. Foi de bola. E agora a gente vai criar aqui o nosso caso de uso, a classe abstrata do caso de uso. Então lembre-se sempre, trabalhe para uma abstração e não para uma implementação. Então, createGeneraUseCase é um abstract class, deixa eu colapsar isso aqui, que estende de useCase que recebe um createGeneraCommand e retorna um createGeneraOutput. Legal, vou quebrar uma linha aqui para ficar mais fácil de enxergar.

**[04:06]** E agora sim, a gente vai para a nossa implementação final. Eu vou até copiar essa string aqui, esse texto, para ficar mais fácil. Então, default, createGeneraUseCase. Foi de bola. Esse cara ele estende de createGeneraUseCase, por isso ele precisa implementar os métodos aqui. Final nos parâmetros, beleza. E quem que a gente tem de dependência aqui? Final, CategoryGated e PrivateFinalGenerated. Então, vamos criar aqui. E aí a gente vai também criar um construtor recebendo esses dois parâmetros aqui.

**[04:56]** Da mesma forma como a gente fez para o categoria, não tem diferença. E a gente vai colocar aqui o object.requiresNoneNull. Bom, vamos lá. Então, vamos ver aqui como é que está a nossa classe de teste. Então, em tese ela já deve ter parado de reclamar. Então, agora perfeito, agora já está buildando. Mas o testezinho ainda vai falhar. Porque a gente ainda não começou a implementar. Então, vamos começar com a implementação. Assim como a gente fez com o de categoria, a gente vai também facilitar. Eu vou fazer um destructuring na mão do nosso comando.

**[05:46]** Então, a command.name, finalvar a name, finalvar a isActive e finalvar a categories. Então, isActive e o categories. Só que aqui o nosso categories é uma lista de string. E a gente vai converter esse cara para uma lista de categoryId. Então, eu vou envolver o categoryId. Vou criar um método privado aqui dentro. E ele vai converter a nossa lista de string numa lista de categoryId.

**[06:33]** Então, deixa eu colocar aqui o final. E a gente vai basicamente fazer aquele processo inverso. String, map e aí categoryId.fromToList. Então, temos aqui as nossas categorias agora. Então, agora o que a gente vai fazer? Bom, vamos lá. Vamos primeiro de tudo instanciar o nosso notification. Assim como lá no categoria, a gente vai utilizar o padrão notificationPattern. Para devolver todos os erros de uma única vez e não um erro quebrado por vez. Então, o primeiro erro que a gente vai colocar aqui é o seguinte.

**[07:21]** A gente vai usar o notification.append. ValidateCategories. Legal. E aí a gente vai passar o categories aqui para ele como parâmetro. Vamos fazer uma paradinha aqui. Ah tá, ele recebe o ValidationRender. Beleza. Então, vamos criar aqui. Ele vai devolver um ValidationRender. E aí a gente vai colocar esse cara como final aqui. Aqui, na validação, a gente vai fazer a mesma coisa que aqui em cima.

**[08:07]** Tá vendo? Vamos criar uma nova notificação e vamos devolver essa notification. Perfeito? Justamente para, se vier vazio, não vai ter problema vir aqui para o append, porque ele pega todos os erros desse cara e vai ser uma lista vazia. Ok. Então, if Category.isEmpty. Vamos quebrar uma linha aqui. Então, se a categoria estiver vazia, a gente já retorna direto, return notification aqui, como se fosse um if guard mesmo. E se for nulo também.

**[08:54]** Então, se for nulo ou vazia, a gente vai retornar direto notification vazio, como um if guard. Combinado. Do contrário, a gente vai chamar o Category.gates.existsByIds, passando aqui os IDs. E esse cara vai retornar finalVarRetrievedIds. Então, quem é esse cara que não existe? A gente vai criar ele agora dentro da nossa interface de categoria e vamos também criar no nosso querido implementação.

**[09:46]** E ele, basicamente, é um método útil que retorna Category.id e se chama existsByIds. E ele vai receber, então, um iterable de Category.id. Iterable de Category.id. Então, IDs aqui. Legal. Vamos até a implementação do nosso Gateway. Eu aperto o comando Option-B para entrar na implementação, mas você pode apertar aqui também. E a gente vai adicionar esse novo método aqui. Eu só também utilizei o próprio IntelliJ para isso, então quando ele está reclamando aqui, eu aperto Option-Return, que seria um Option-Enter, Ctrl-Enter, acho, ou Alt-Enter de vocês, se for Windows, e implementMethods. Então, facinho.

**[10:40]** Isso aqui vocês já deveriam saber nessa altura do campeonato. E o que eu vou fazer aqui é, basicamente, retornar uma collection.emptyList. A gente não vai fazer essa implementação agora, porque a gente vai implementar quando chegar na camada de infraestrutura de general. Vamos deixar esse todozinho aí. E não sei se você conhece, mas é possível ver os todos aqui embaixo. Então, tem uma parte de todozinho aqui. Vamos deixar esse todo aí. Por hora a gente retorna sempre uma lista vazia. Não tem problema. Vamos voltar aqui para o nosso cara.

**[11:26]** O que esse cara vai fazer é, ele vai receber uma lista de IDs e vai buscar no banco para ver quais desses IDs estão presentes e vai retornar para a gente e a gente sabe quais IDs realmente existem. Então, para a gente validar. Se tiver alguma ID aqui que não existe, a gente vai retornar um erro. Então, vamos fazer aqui um outro if, que é o seguinte. Vamos verificar se a lista de IDs. Então, ids.size. Se essa lista aqui for diferente do que a gente buscou, a gente vai lançar um erro de validação. Então, basicamente, vamos fazer o seguinte.

**[12:12]** Vamos pegar essa lista aqui que a gente tem. finalvar commands.ids == new ArrayList O que eu estou fazendo aqui? Eu vou gerar uma cópia defensiva dessa lista aqui. Eu vou gerar uma nova lista para que essa lista nova, a gente possa trabalhar com a mutabilidade em cima dela. Mutabilidade com base em quê? Com base nisso aqui. removeAllRetrievedIDs Então, eu vou pegar essa lista que veio de entrada e vou remover todos os IDs que eu encontrei no banco.

**[12:59]** Ou seja, esses IDs que sobraram são os IDs que eu não encontrei no banco. Logo, são IDs inválidos. E é isso, claro, que a gente vai usar. Então, basicamente, comands.ids.string.mapGetValue Eu quero a string do identificador. .joining E aí, põe uma vírgula aqui. finalvar missingIDs Então, esse cara vão ser os IDs. Eu até posso fazer o seguinte. missingIDs missingIDs, beleza. missingIDsMessage Show de bola.

**[13:44]** Então, esse cara aqui, a gente vai ter essa mensagem. E aí sim, a gente vai no notification.appendNewError e colocar aqui esse texto. Então, a gente pode colocar Categories could not be found E aí, a gente põe o %s.formatted passando aqui a listagem de IDs. Excelente. Então, validamos os IDs que vieram de categoria e vamos voltar para a lógica principal. Agora, a gente vai fazer uma nova alteração também na nossa interface de notification. Aqui na nossa interface do ValidationRender a gente tem esse método aqui que é o Validate.

**[14:38]** O Validate, hoje, retorna uma instância de ValidationRender para que a gente possa ter uma interface fluente. Mas, vamos fazer uma alteração para ficar um pouquinho mais útil esse cara. Vamos vir aqui no nosso Validation. A gente vai converter o Validation para retornar um valor. Então, ele agora retorna um valor genérico que basicamente é T. Então, ele retorna qualquer coisa. Aqui, ele é T. E aí, a gente vai mudar a resposta do método Validate para não retornar mais um ValidationHandler. E sim, T. Ele vai retornar T. Que é basicamente um tipo inferido com base no retorno dessa nossa interface Validation.

**[15:28]** E por que a gente está fazendo isso? Agora, vamos só adequar no Notification. Então, Validate não retorna mais um Notification. Ele vai retornar T. Esse cara recebe T. Ele basicamente retorna aqui. E aí, se acontecer algum erro, ele vai retornar nulo. E a gente também vai mudar no TrollsValidationHandler para esse cara aqui. Ele recebe T. T, T. T, T. Engraçado, né? Retorna T. E aqui, retorna nulo. Beleza. Esse cara não precisa mais. Show de bola, porque agora ele tem um retorno ali. Beleza. Então, adequamos.

**[16:13]** E por que a gente fez essa adequação? Para que a gente possa utilizar dessa maneira. Notification.Validate E aí, a gente vai passar uma lambda que é chamar o Genera.NewGenera passando a name e passando isActive. Ou seja, a gente agora consegue colocar aqui a genera. A gente consegue assinalar para uma variável o resultado deste Validate que é chamar o NewGenera. E isso porque o nosso NewGenera ele lança uma exception. Lembra que agora ele, diferente do categoria, o Genera ele se auto-valida. Então, ele lança um Notification.Exception que extende o Domain.Exception. E aqui no nosso Validate ele tem um try-catch.

**[16:59]** Ele faz um catch aqui, o Domain.Exception pega todos os erros e adiciona o Notification.Handler. Agora sim, a gente tem o nosso querido Genera aqui. E aí, a gente vai fazer igual o outro. Então, vamos validar Notification.HasErrors Se tiver erro no Notification, a gente vai lançar um ThrowNewNotificationException ele demanda uma mensagem e demanda o Notification. Se não tiver nenhum erro significa que deu todo sucesso nas validações. Então, significa que a gente pode chamar o ThisGenera.Create passando o nosso Genera e depois pegar esse cara e passar pro Category Genera.Create Genera.Output.From esse cara.

**[17:51]** Show de bola e aí que a gente pode colocar. Então, CouldNotCreate Aggregate Genera. E aí, o Notification.Handler aqui. Bacana? Vamos executar o nosso teste pra ver se está passando o cenário feliz aqui. Executando o nosso teste. E o cenário feliz passou como o esperado. Então, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a02-testes-unitarios-do-caso-de-uso-de-criacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
