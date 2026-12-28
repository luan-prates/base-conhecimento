---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 7
titulo: "Testando método de verificação do produto"
duracao: "10:11"
status: transcrita
conteudo_id: 9262
video_id: "76227417-e9d1-4cda-abc5-274a37de907d"
temas: []
---

# Testando método de verificação do produto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Implementando validateProducts](../m09-checkout/f323-m09-a06-implementando-validateproducts.md) · [Implementando verificação de stock](../m09-checkout/f323-m09-a08-implementando-verificacao-de-stock.md) →

## Transcrição

**[00:00]** Bom pessoal, agora qual que vai ser a nossa pegada? Eu quero continuar a validação desse método aqui, porque eu quero validar inclusive se esse produto está no estoque. Então para isso, o que eu vou fazer? Eu vou criar mais um degrau aqui nos meus testes, chamado de describe, e eu vou colocar aqui esse cara, place order, na realidade não, validateProductsMethod, e nesse meu validateProductsMethod a gente vai colocar as funções relacionadas a ele.

**[00:53]** Então daí eu acho que fica muito, mas muito mais fácil a gente conseguir, como que eu posso dizer, opa, não foi aqui né, fica muito mais fácil a gente conseguir separar as coisas. Primeira coisa que eu vou fazer aqui nessa minha verificação é realmente ver se o meu produto está, se ele existe e se ele foi selecionado. Então primeira coisa que eu vou fazer aqui, antes de criar aquele it, should, etc, eu já vou colocar aqui e já vou criar uma variável, uma constante aqui, chamado de placeOrderUseCase, é igual a new PlaceOrderUseCase, porque eu vou reaproveitar esse cara aqui dentro de todos os contextos.

**[01:48]** E o primeiro ponto aqui é, should throw an error if no products are selected, é isso mesmo que eu quero fazer aqui no final das contas. Vamos ver se o meu copilot, ele me ajuda ou me atrapalha hoje aqui. Pra ver se ele está me ajudando ou me atrapalhando, esse cara, vamos ver, vamos ver como é que ele funciona. Então vai ser da seguinte forma, eu vou ter um input, que é o PlaceOrderInput de throw, clientId, eu vou colocar aqui, por exemplo, 0, e products em branco, e eu vou dar um await aqui pra mim com PlaceOrderUseCase, como que eu estou colocando forçado, eu vou colocar ele dessa forma, reject to throw, e daí eu vou ter aqui, new error, no products selected.

**[02:45]** Vou rodar esse cara aqui e vamos ver se ele passa. Passou, estou no meu primeiro ponto aqui, então estou feliz, contente da vida que está tudo funcionando. Agora eu vou para o método que dá mais trabalho aqui pra mim, que no final das contas é quando a gente tem problema de estoque, então eu vou colocar assim, it should throw an error when product is out of stock, aqui pra gente. Então esse aqui é o que vai dar mais trabalho. Por que vai dar mais trabalho? Porque eu vou ter que mockar, inclusive, a façade do produto.

**[03:31]** Então nesse caso, a primeira coisa que eu vou fazer aqui, eu vou criar um const, eu vou criar um mockProductFaçade, e esse mockProductFaçade, o que ele vai fazer aqui no final das contas pra gente. A gente vai, define aqui, aqui está viajando, eu vou criar um método chamado checkStock, que é exatamente esse mock que o camarada vai chamar, que o nosso product façade vai fazer. E aqui nesse cara, então a gente vai precisar passar o seguinte, eu vou ter que passar falando que eu tenho um productId, que vai receber um productId, que é uma string aqui pra mim.

**[04:17]** E o resultado desse meu camarada vai ser productId, e o estoque que o cara vai receber. E o estoque, eu vou fazer uma brincadeira aqui, que vai ficar um pouco mais fácil pra gente. Eu vou fazer assim, o productId, caso a gente tenha, se sim, vai dar zero, se não, a gente vai ter um aqui, então vai ficar mais fácil pra gente conseguir simular esse camarada. E depois é isso aqui, agora eu só tenho que acertar as minhas chaves aqui, teorico Copilot não ajuda a gente com as chaves. Então vamos lá, abre, abre, productId, abri e fechei, aqui, é aqui que está a sacanagem, não tem isso, aqui vai ser um promise.resolve, que ele vai resolver um productId, e depois desse cara, a gente vai ter mais um cara desse aqui, e depois desse cara, a gente vai ter esse cara aqui.

**[05:36]** Beleza, então agora o que a gente fez, a gente mocou esse cara aqui, então toda vez que for chamar um checkstock, a gente vai ter essa pegada aqui, baseado no ID do produto, a gente vai ter ou não estoque aqui na nossa brincadeira. Legal? Bom galera, agora que a gente tem essa história aqui, em relação a nossa façade, o que que eu vou fazer? Eu vou rodar aqui o meu PlaceOrderUseCase, mas pra isso eu vou forçar, novamente com testExpectError, eu vou forçar o seguinte, que a minha façade é igual mocProductFaçade, mas a gente sempre trabalha com método dessa forma, então vai ficar assim, legal? E agora, a gente vai fazer as brincadeiras.

**[06:24]** Eu não vou utilizar const, porque a gente vai mudar várias vezes o projeto, então eu vou colocar input é igual a PlaceOrderInputDto, onde o clientId vai ser zero, e o product, aqui nesse nosso caso, a gente vai tipar o product, que é productId, não tem quantity, nada disso, nosso productId vai ser 1 aqui, por exemplo, não tem problema, tudo certinho aqui pra gente, beleza, e agora a gente vai começar a trabalhar com o expect, o expect nesse caso, que a gente vai fazer, vai ser o seguinte, eu vou colocar expect, que é o nosso PlaceOrderUseCase, validateProduct, recebe input, rejectStroke, e esse stroke aqui, ele vai retornar pra gente um newError, product1, eu vou colocar até mudar um pouquinho, isNotAvailableInStock, legal?

**[07:35]** Então aqui a gente já conseguiu fazer o nosso primeiro teste, esse aqui é o nosso primeiro teste que a gente vai trabalhar, mas fora isso, o que acontece? Eu quero mudar essa parada e passar mais produtos aqui no nosso teste, então eu vou mudar o meu input, eu vou falar o clientId é zero, mas os meus products, o productId aqui vai ser zero, e esse cara aqui, o productId vai ser 1, aqui beleza, o que as minhas chaves aqui do Copilot estão fazendo rolo, aqui, espera um pouquinho galera, esse cara tá aqui, daí eu tenho o meu input que tá aqui, e depois o meu input eu tenho aqui, beleza, e agora o que eu vou fazer, eu vou fazer um outro expect aqui pra gente, e não vai ter problema nenhum, então eu vou até copiar esse cara, vou colar esse cara, mas vai ter uma diferença aqui pra gente, que vai ser o seguinte, eu também, além de ele dar esse erro, eu vou fazer o seguinte, eu vou dar um expect, mock, aqui, o productFacade, ele foi chamado 3 vezes, porque fez 3 vezes?

**[09:12]** Porque ele pegou uma vez, duas, três, legal? Agora nós vamos mudar essa parada novamente, e a gente vai adicionar mais input e mais caras aqui, vamos lá, somente pra garantir que o nosso teste tá indo legal, então vou colocar aqui, vamos lá, 1 e 2, e o meu expect aqui, é que ele tenha chamado 5 vezes, maravilha galera, então tá feito o nosso teste aqui, vamos dizer assim, que é um dos testes mais chatinhos aqui, porque a gente tem, é bastante coisa, mas eu acho que vale a pena a gente testar, porque a gente vai validar o estoque. Próximo vídeo, o que nós vamos fazer?

**[09:58]** Nós vamos fazer a implementação, porque se eu rodar esse cara aqui, provavelmente agora ele não vai passar, então tem bastante coisa aqui com problema, então vamos botar pra rodar no próximo vídeo, vamos nessa.

---

← [Implementando validateProducts](../m09-checkout/f323-m09-a06-implementando-validateproducts.md) · [Implementando verificação de stock](../m09-checkout/f323-m09-a08-implementando-verificacao-de-stock.md) →
