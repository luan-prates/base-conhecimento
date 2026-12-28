---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 9
titulo: "Criando teste de getProduct"
duracao: "08:07"
status: transcrita
conteudo_id: 9264
video_id: "a03da05d-8a2f-49b2-bb08-01799e219df4"
temas: []
---

# Criando teste de getProduct

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Implementando verificação de stock](../m09-checkout/f323-m09-a08-implementando-verificacao-de-stock.md) · [Implementando getProduct](../m09-checkout/f323-m09-a10-implementando-getproduct.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai para a nossa outra etapa, que é recuperar os dados do produto. Primeiro a gente verificou se o produto existe, se ele tem produto no estoque e agora a gente vai pegar os dados do produto aqui. Para isso nós vamos criar mais testes para nos ajudar aqui com essa nossa saga. Deixa eu deixar aqui que daí fica melhor para a gente ver. Para isso eu vou dar um describe, e nesse describe eu vou chamar getProductMethod, que a gente vai testar aqui para gente, porque a gente vai criar um método específico para isso.

**[00:56]** E agora, o que eu vou fazer? Antes de tudo, eu quero trabalhar com datas e horas, com timers, e a gente vai ter que mexer com bastante coisa. Eu vou mostrar para você o porquê. Então eu vou colocar aqui um BeforeAll, e nesse BeforeAll eu vou colocar um Jest.useFakeTimes, e aqui ele tem uma opção, que é o Modern, legal? E eu tenho também um Jest.setSystemTime para a nossa MockDate, e a gente já vai falar sobre isso aqui para a gente, e depois nós temos esse cara aqui para a gente conseguir trabalhar.

**[01:57]** E o porquê que eu estou dizendo isso aqui, galera? Porque eu acho que a grande sacada aqui é que na hora de a gente contratar, na hora de a gente pegar produto, etc, a gente precisa setar data, senão as coisas vão dar ruim. Então para nos ajudar aqui com isso, de cara, o que eu vou fazer? Eu vou criar uma constante aqui chamada de MockDate, e eu vou colocar um NewDate de 2000,1,1 aqui para a gente conseguir trabalhar, legal? Então agora eu consigo brincar aqui com as datas e ter um pouco mais de controle sobre o meu programa, então isso é um ponto importante. E depois que acontecer tudo isso, after all, eu vou falar para o Jest utilizar real timers aqui para a gente.

**[02:49]** Então aqui a gente consegue trabalhar um pouco mais com datas e não ter essa loucura da data e hora ficar se mexendo e coisas desse tipo, legal? E novamente nós precisamos fazer o seguinte, criar o nosso use case aqui. Então eu já vou colocar aqui o expectError, const placeOrder useCase igual a new placeOrder useCase, e agora sim nós vamos para o nosso it, e esse it vai ser o seguinte, should throw an error when product not found aqui para a gente.

**[03:38]** Porque apesar de já ter feito essa verificação, a gente antes de recuperar o produto tem que verificar se realmente o produto existe ali para a gente. Então nesse momento o que eu vou fazer? Eu vou criar um MockCatalogFacade, porque é daí que eu vou pegar os dados do produto. Olha só que muito louco, galera. Então olha como é que é interessante a gente trabalhar com as façades que são outras áreas do sistema e nesse momento eu consigo isolar no meu teste. E aqui eu vou dar um find Jest, vamos ver se o nosso camarada nos ajudou, na realidade não, deixa eu tirar daqui senão ele vai mais nos atrapalhar. Então eu vou colocar assim, find, dois pontos Jest, ponto Fn e aqui eu vou dar um MockResolvedValue NULL, legal?

**[04:32]** Ou seja, como se ele não tivesse encontrado nenhum produto aqui para mim. E aí nesse momento que eu vou colocar aqui também um testExpectError porque eu vou falar o seguinte, olha só. Eu vou falar que o PlaceOrderUseCase está recebendo o CatalogFacade e esse cara aqui é um CatalogFacade aqui mesmo, mas ele é um Mock que a gente vai trabalhar. E agora o que eu vou fazer? Eu vou fazer um await expect aqui para mim e eu vou colocar um PlaceOrderUseCase, get products, vamos colocar aqui a versão do meu product, não precisa estar no objeto, esse cara aqui, reject to throw e aqui eu vou dar um newErrorProductNotFound aqui para mim e aqui eu estou feliz e contente, vamos ver, PlaceOrderUseCase, get products, recebi esse cara aqui, to throw newErrorProductNotFound, recebi esse cara aqui e esse cara aqui.

**[05:51]** Está certo isso aqui, a única coisa que está estranho é o porquê que esse cara está dando ruim aqui para mim, vamos lá, PlaceOrderUseCase, PlaceOrderUseCase, get products, ah é get products, já começa por aqui e esse zero aqui é uma string, é isso, o id do meu produto, aí assim a gente começa a olhar, PlaceOrderUseCase, get products, recebe o zero, reject to throw newErrorProductNotFound aqui para mim. Vamos tentar entender o porquê que ele não está conseguindo receber aqui o nosso get product aqui, ele está reclamando do meu get product e isso aqui deixa eu dar uma olhada, provavelmente eu estou fazendo alguma besteira, vamos olhar com calma agora aqui, PlaceOrderUseCase, underline catalogueFaçade igual mock catalogueFaçade, perfeito, await, expect, PlaceOrderUseCase, get products, abri esse cara, fechei, reject to throw newError, e esse cara aqui, ele fecha e terminou, deixa eu dar esse cara aqui somente para ver o que ele vai colocar, é ele está trabalhando galera, eu vou deixar isso aqui por enquanto, porque eu não estou vendo erro

**[07:31]** muito grande nisso aqui, em tese está certo, o que a gente tem que fazer é implementar o nosso método de get product, inclusive lá no nosso PlaceOrderUseCase, para que nós possamos no final das contas, botar essa parada aqui para rodar, beleza, então no próximo vídeo a gente vai fazer, e se esse erro aqui a gente descobrir, a gente seta lá, é alguma coisa de tipagem, a gente olha com calma essa parada aqui, um grande abraço e até o nosso próximo vídeo.

---

← [Implementando verificação de stock](../m09-checkout/f323-m09-a08-implementando-verificacao-de-stock.md) · [Implementando getProduct](../m09-checkout/f323-m09-a10-implementando-getproduct.md) →
