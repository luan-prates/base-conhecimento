---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 11
titulo: "Testando nossa Facade"
duracao: "10:30"
status: transcrita
conteudo_id: 8506
video_id: "9589131f-1b25-4870-a234-08d199ce8fc8"
temas: []
---

# Testando nossa Facade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Implementando Facade](../m04-iniciando-projeto-exemplo/f323-m04-a10-implementando-facade.md) · [Implementando Factory para nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a12-implementando-factory-para-nossa-facade.md) →

## Transcrição

**[00:00]** Bom, pessoal, implementamos a nossa façade. O que eu quero fazer agora, aqui pra gente, é simplesmente fazer com que a nossa façade funcione. A gente tem que verificar que, quando nós executarmos, nós vamos ter o resultado que a gente precisa. Então, como que nós vamos fazer? A gente vai criar um teste. Então vamos lá, façade, product-adm.façade.spec.ts, legal? E aqui esse cara vai ser da seguinte forma, eu vou dar um describe, product-adm.façade.test, e esse cara aqui, a gente vai utilizar o banco de dados.

**[00:55]** Então o que eu vou fazer? Eu vou atrás de um repositório, porque eu vou copiar, galera. Eu não vou gastar o nosso esforço, o nosso querido tempo, pra fazer algo repetitivo. Então vou copiar a nossa comunicação com o banco de dados, porque a gente vai precisar do repositório. Por que que ele tá dando ruim aqui nos nossos testes, galera?

**[01:47]** Ele tá falando que, ah, aqui é const, SQLite, será que eu esqueci do const no outro? Esqueci, hein? Aqui, e aqui o nosso product model, e aqui eu tenho o meu SQLite, ah, lembrei, galera. Já saquei que eu tô errado. Aqui, ó, eu dei um let aqui no meu SQLite, maravilha! Agora que a gente já tá com o nosso arquivinho de teste todo bonitão, a gente vai adicionar um produto. Então vamos lá, it should create a product, e agora o que que eu vou fazer?

**[02:42]** Pra eu fazer isso, eu preciso de um repositório, eu preciso de um caso de uso, eu preciso injetar o repositório no caso de uso, e preciso criar a façade e injetar o caso de uso na façade. É isso que a gente vai precisar fazer, né? Então o que que eu vou fazer nesse início aqui? Eu vou fazer o seguinte, const productRepository é igual a new productRepository, aí eu vou ter que dar um const addProductUseCase é igual a new addProductUseCase passando o repositório. Agora eu preciso da minha façade, eu vou dar um const productFaçade é igual a new productAdmFaçade, e aqui dentro ele recebe um addUseCase, que é o nosso addProductUseCase, e aqui ele recebe um checkStockUseCase, que eu não tenho ainda, então eu vou deixar ele como undefined, será que ele vai deixar e deixar como undefined, deveria né?

**[04:03]** const productFaçade checkStockUseCase. Vamos olhar como é que está esse cara aqui, StockUseCase, ele está chamando. Então vamos lá, é StockUseCase, vou deixando esse cara como undefined porque a gente não criou ainda esse caso de uso, legal? E agora o que eu vou fazer simplesmente, eu vou criar um input, const input é igual a id é 1, product 1, price, o stock não é price né, purchase, price, stock 10, beleza, e eu tenho um description também né, description, product 1 description, tá?

**[05:17]** E agora o que eu vou fazer galera, simplesmente eu tenho que fazer isso aqui, eu vou chamar minha façade, e vou executar o addProduct, agora galera, é isso que eu quero que você preste atenção, essa chamada aqui, eu não estou chamando o caso de uso direto, eu estou chamando a minha façade, a minha façade eu não sei o que tem por trás dela, todos os meus módulos, todo mundo que for precisar chamar o addProduct está chamando através daqui, logo eu não sei o que está atrás disso, isso que é o mais bonito de tudo isso e vai ficar muito mais fácil agora de eu trabalhar, como que eu sei que essa parada vai estar funcionando?

**[06:07]** Eu vou dar um find no meu produto, somente para ver se vai, const product, find 1, aqui para mim, deixa ele importar, não, estou viajando, é awaitProductModel.find1, e agora eu vou fazer a verificação, expect product to be defined, productId to be input.id, name, description, purchasePrice e o stock, legal?

**[07:02]** E agora, o que que simplesmente vai acontecer, eu vou rodar o meu teste e vamos ver se ele vai funcionar, npm test, e não funcionou, e não funcionou galera, cannot read properties reading close, bom, por enquanto ele não está reclamando, vamos ver, vamos ver o que está acontecendo, estou dando um let do SQLite, aí eu tenho um beforeEach, aí eu tenho um afterEach, e depois eu consigo, começo a adicionar esse cara aqui, depois que eu adiciono esse cara aqui, acabou, o que será que está acontecendo?

**[08:27]** Vamos lá meu povo, vamos tentar entender o que está acontecendo, eu vou fazer um teste só para ver se a raiz do problema está sendo o nosso afterEach mesmo, vou comentar esse afterEach só para ver onde pode estar sendo o problema, aí ó, ah, na realidade o erro está dando no productRepository, não está dando o erro aqui para a gente, o erro está dando em outro lugar galera, no nosso productRepository, será que eu fiz alguma besteira, mexi sem querendo o nosso productRepository, é esse cara aqui que está dando ruim, e eu lembro de ter copiado as coisas daqui né, deixa eu comentar esse cara só para ver se pode ser alguma coisa referente daqui, vamos lá, galera é o nosso afterEach, awaitSqlite.close, bom eu vou deixar isso comentado e eu prometo que no nosso próximo vídeo eu falo isso aqui para vocês, mas a gente tem mesmo assim uma notícia muito boa, que o nosso teste da façade passou, e como o nosso teste da nossa façade querida passou, a gente está feliz porque agora todo mundo que quiser adicionar um produto adiciona via nossa façade e adicionando

**[10:08]** via nossa façade a gente está feliz e contente porque a gente não tem mais aquele bendito acoplamento, maravilha, próximo vídeo eu verifico essa parada aí, que está dando bem serrinho, eu não sei porque realmente, não quero gastar o seu tempo com isso, e também a gente vai começar a falar um pouco sobre Factory, legal? Grande abraço para você, tudo de bom, até o nosso próximo vídeo.

---

← [Implementando Facade](../m04-iniciando-projeto-exemplo/f323-m04-a10-implementando-facade.md) · [Implementando Factory para nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a12-implementando-factory-para-nossa-facade.md) →
