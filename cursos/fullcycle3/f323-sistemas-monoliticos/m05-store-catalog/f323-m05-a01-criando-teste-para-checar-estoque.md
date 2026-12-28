---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 1
titulo: "Criando teste para checar estoque"
duracao: "09:07"
status: transcrita
conteudo_id: 8613
video_id: "e1eef05a-85ef-413d-ba3c-bae0a54ba870"
temas: []
---

# Criando teste para checar estoque

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Implementando Factory para nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a12-implementando-factory-para-nossa-facade.md) · [Implementando CheckStockUseCase](../m05-store-catalog/f323-m05-a02-implementando-checkstockusecase.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora aqui, o que a gente vai fazer no final das contas? Nós vamos terminar esse módulo aqui em relação à administração dos nossos produtos. E por conta disso, a gente precisa fazer a verificação de estoque, ou seja, retornar a quantidade de estoque de um produto, porque no final das contas, quando alguém for tentar fazer alguma compra, ele precisa ter garantias de que o nosso produto existe em estoque. E é por conta disso que se você verificar, na nossa façade, nós temos aqui um cheque estoque, ou seja, no final das contas, a gente tem uma verificação que a gente vai conseguir trabalhar com o nosso estoque aqui.

**[00:55]** Então o que acontece? Nesse nosso caso, o que nós vamos ter que fazer? A gente vai ter que criar um use case, para que nós possamos fazer a verificação do nosso estoque. O nome do use case que eu vou criar, adivinha, um nome bem sugestivo, né? Cheque estoque, legal, poderia ser getstoque também. E agora, como todo use case, eu preciso de um DTO. Então eu vou colocar aqui, cheque traço estoque ponto DTO ponto TS, legal, e nesse nosso DTO, nós vamos ter aqui um export interface cheque estoque input DTO, legal, e o que a gente vai precisar ter aqui nesse nosso caso?

**[01:43]** Um product ID, ou seja, vai passar o ID do produto, para que nós possamos receber no final das contas o nosso estoque. Então eu vou dar um aqui para a gente, um export interface cheque estoque DTO, e aqui a gente tem que ter o resultado com o número do estoque. Só para garantir, eu vou colocar também aqui o product ID, uma informação adicional, não seria necessariamente obrigado, mas eu vou colocar aqui. Então todo mundo que faz a nossa chamada para o caso de uso, ele vai passar o produto e a gente vai retornar o estoque e o ID do produto também novamente, legal? E agora, o que nós vamos fazer no final das contas?

**[02:28]** Nós vamos criar o nosso use case, então vamos lá, cheque traço estoque ponto use case ponto spec ponto TS, é isso mesmo. Eu já vou começar criando aqui para a gente, os testes para facilitar um pouquinho a nossa vida, tá? Então a primeira coisa que eu vou precisar fazer aqui, eu vou criar um produto fake aqui para que nós possamos fazer essa verificação. Então eu vou colocar aqui const product é igual a new product aqui para a gente, legal? Nesse nosso new product, o que eu vou ter que passar nesse meu produto? Eu vou passar o name do meu produto, que vai ser o product, a description product description, o price e o estoque desse produto aqui para mim.

**[03:20]** Por que ele está dando ruim aqui para mim, gente? Ele está dando o price que é number, ah não, é purchase price, ou seja, o preço de compra do nosso produto. E agora eu vou criar um mock no nosso repositório para que a gente possa manipular as nossas funções. Então eu vou dar aqui um const mock repository, legal? Que vai ser no final das contas essa nossa função, que vai retornar aqui para a gente duas coisas, o que a gente precisa? Se você for olhar o nosso repositório, na nossa gateway, eu tenho o add e o find, e eu preciso implementar esses dois caras aqui. O add, no nosso caso aqui, ele não vai fazer nada, então eu vou colocar jest.fn, não vai retornar nada.

**[04:13]** Já o find, esse cara sim, ele vai ter que retornar o nosso produto inteiro aí para gente. Então nesse nosso caso aqui, eu vou colocar find jest.fn, e esse cara aqui, ele vai mockear retornando um valor, mock return value, legal? Onde eu vou retornar o meu produto, legal? Porém esse cara, ele é uma promise, então eu vou dar aqui um promise.resolve, e aqui eu vou passar o meu produto, legal? Então todas as vezes agora que eu chamar o meu mock repository e chamar o find nessa função, for chamada, a gente vai receber esse produto ali como resposta.

**[05:01]** Isso vai ser extremamente importante aí pra gente, legal? E agora, o que nós vamos fazer? Eu vou criar o nosso teste aqui, tá? Eu vou colocar check, stock, use case unit test, tá? Onde esse cara aqui vai retornar algumas condições. Nessa nossa condição, eu vou fazer o seguinte, eu vou falar que eu quero adicionar um novo produto, legal? E uma vez que eu adiciono um novo produto, eu vou, por exemplo, na realidade não, eu quero apenas verificar se esse cara existe, né?

**[05:48]** Então eu vou fazer o seguinte, it should get stock of a product, legal? E agora que a gente tem esse cara aqui, esse cara aqui vai ser um async, aqui pra gente. E como que a gente vai fazer então aqui, galera? Primeira coisa que a gente vai precisar, nós vamos ter que mockar o nosso repositório. Então eu vou colocar const product repository é igual a o nosso mock repository. E agora vem o nosso pulo do gato, nós vamos ter que chamar o nosso use case, legal? E o nosso use case vai ser o que?

**[06:33]** Check, stock, use case é igual a new check, stock, use case recebendo o nosso product repository. E agora, o que que eu vou fazer? Eu vou pegar o meu input, que é const input, e o meu const input aqui no final das contas ele vai ter um product id que é 1, aqui por exemplo, legal? E nós vamos executar esse nosso use case. Então eu vou dar um const result é igual ao check, stock, use case que é o nosso execute. E agora eu vou querer algumas coisinhas que aconteçam pra gente. Primeira coisa, eu quero ter a garantia de que esse nosso método find, ele foi chamado dentro do meu use case.

**[07:22]** Então o que que eu vou fazer? Eu vou dar um expect product repository.find have to have been called with, have been called na realidade, aqui pra gente. Então eu quero garantir que esse meu find foi chamado. E agora eu quero, no final das contas, ter um outro cara que, ah, aqui eu estou esquecendo o meu id, o id do meu produto é igual a new id, sabia que tinha alguma coisa estranha galera. Aqui. E agora, o que que eu quero? Eu quero o seguinte, eu quero que o resultado que é travido aqui pra gente, nós tenhamos o seguinte ponto.

**[08:13]** Eu vou dar um expect result to equal, e esse result eu vou colocar ponto, deixa eu ver se esse cara dá um execute, ele tem um input, ele vai ter o nosso dto e eu vou colocar que o meu product id to be one. E o nosso outro expect é que o nosso stock seja 10 aqui pra gente. Então esse é o resultado que eu estou esperando do meu teste. Obviamente o meu teste ele vai falhar porque eu não tenho o meu use case.

**[08:58]** Então agora a gente vai implementar o nosso use case. Pra gente fazer isso, a gente vai continuar no nosso próximo vídeo. Então vamos nessa.

---

← [Implementando Factory para nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a12-implementando-factory-para-nossa-facade.md) · [Implementando CheckStockUseCase](../m05-store-catalog/f323-m05-a02-implementando-checkstockusecase.md) →
