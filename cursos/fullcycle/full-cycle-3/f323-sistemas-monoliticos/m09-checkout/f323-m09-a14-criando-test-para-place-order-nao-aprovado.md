---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 14
titulo: "Criando test para place order não aprovado"
duracao: "10:30"
status: transcrita
conteudo_id: 9269
video_id: "57af5e6c-2c86-4994-9fe8-921ff3a117a3"
temas: []
---

# Criando test para place order não aprovado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Preparando testes para place order](../m09-checkout/f323-m09-a13-preparando-testes-para-place-order.md) · [Implementando processamento de pagamento](../m09-checkout/f323-m09-a15-implementando-processamento-de-pagamento.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior, nós fizemos uma preparação mode hard aqui para a gente. A gente preparou o nosso client, a gente criou a façade de client, a façade de payment, do repositório, a de invoice, nós criamos o objeto do Place Order Use Case, nós criamos um array de produtos, nós criamos também a validação mocada de um produto para não retornar nada aqui para a gente, mas ao mesmo tempo a gente colocou um SPY só para garantir que o Validate Product está chamando, nós criamos um outro SPY aqui para garantir que o Get Product do Place Order Use Case está sendo chamado e o Mock Implementation é, no final das contas, é que o Get Product vai retornar para a gente, a partir do ID do produto, uma lista de produtos, então ele vai retornar um array de produtos com o Key e Value do produto, que é esse Key e Value do produto aqui, é basicamente isso que aconteceu.

**[01:14]** Então, pode ver que ele está trazendo o produto 1 ou o produto 2 aqui para a gente, e dentro do produto 1 tem esse valor, dentro do produto 2 tem outro valor, beleza? Agora o que a gente quer fazer? A gente quer fazer um teste para garantir quando um produto não é aprovado, então esse aí que é o nosso objetivo principal agora, porque até agora o que a gente fez foi simplesmente preparar o meio de campo, legal? Então agora, em relação a isso, nós vamos trabalhar em cima desses caras, então para isso eu vou fazer o seguinte, eu vou criar aquele It, Should Not Be Approved, onde eu tenho um Async, e agora nesse cara aqui, o que a gente vai fazer?

**[02:17]** Nós vamos chamar o MockPaymentFacade.process, legal? E esse process aqui, como é que vai ser? A gente vai chamar o MockPaymentFacade.process.MockReturnValue, e aqui nesse nosso return value eu vou retornar os dados de uma transação, que eu já tenho aqui os dados de uma transação como que a gente precisa, que é uma transação aqui normal. Então com isso, toda vez que a gente dá um process no nosso Mock, a gente sabe que a gente vai receber os dados dessa nossa transação.

**[03:09]** E agora a gente vai setar o nosso DTO, que é o Const Input Place Order Input DTO, que vai ser o Client ID e os meus produtos, e os meus produtos não são dessa forma, eu vou ter um Product ID 2.1, depois eu vou ter um Product ID 2 aqui para mim, e daí eu fecho esse cara, e eu vou esperar, como output, um Await Place Order Use Case Execute aqui para mim.

**[04:03]** E se o Await aqui não está rolando, é porque eu não coloquei o Async aqui em cima. Por que o meu Await não está deixando? Pô, mas estou com o Async aqui em cima. Ah, olha aqui galera, eu já estava fazendo uma besteirinha, esse cara é aqui. Olha só, é muito fácil se perder nessas aspas, galera. Então, agora que a gente está com esse output, a gente vai para os nossos Expects, e esses nossos Expects, a gente pode fazer algumas coisas que eu quero experimentar.

**[04:51]** Vamos lá. Um dos Expects, que vai ser um Output.InvoiceID to be NULL. E o porquê disso? Porque se a transação não é para passar, não é para ter invoice gerado, legal? O Expect Output.Total, de qualquer forma, ele tem que ser 70, baseado na soma dos nossos produtos, legal? Os produtos que eu estou esperando, eles tem que ser Output.Products, eles tem que ser Output.ToStreet equal aos produtos que eu estou colocando aqui, que é o Product1, virgula 1, o Product2 aqui para mim, depois esse cara aqui, aqui para mim.

**[06:16]** Outro teste que eu quero ter certeza agora aqui, é o meu Expect. Eu vou dar um Expect.MockClientFacade.Find, ele tem que ter sido chamado, to have been called uma vez, legal? O MockClientFacade no Find, ele tem que ter sido chamado com o ID, com esse parâmetro.

**[07:11]** O meu ValidateProduct, ele tem que ter sido chamado uma vez. O meu ValidateProduct, ele tem que ter sido chamado realmente com o meu input. E o meu GetProduct, ele tem que ter sido chamado duas vezes. E o meu Expect.MockCheckoutRepo.AddOrder, ele tem que ter sido chamado uma vez, aqui para mim. Show? Então com isso aqui galera, eu consigo ter bastante informação aqui para mim.

**[08:02]** Outra coisa que eu vou ter que verificar aqui, é em relação ao meu pagamento. Então eu vou ter que colocar Expect.MockPaymentFacade.Process, to have been called one time. E o MockFacade, ele tem que ser chamado como? E agora sim, um OrderId, que é igual a um Output.Id, com um Amount de Output.Total, aqui para gente.

**[08:58]** E maravilha! Legal? E a gente tem que garantir que a geração do invoice nunca foi chamada. Que é esse cara aqui, o MockInvoiceFacade. Olha, eu tenho um erro de typo aqui, provavelmente na hora que eu criei aqui, deve ter ido também. Vamos colocar aqui o MockInvoiceFacade. Show de bola! Então com isso aqui, eu consigo garantir que o meu produto não passou, que a minha transação não passou aqui para mim.

**[09:52]** Galera, olha, o que eu tenho para falar para vocês é o seguinte. Não existe bala de prata, não existe mágica, existe trabalho duro. E as vezes tem testes, quando eles tem muita coisa que ele acaba fazendo, como um caso de uso, a gente tem que fazer esses comportamentos. Isso porque a gente está falando caso tenha sido aprovado. Não tenha sido aprovado, a gente vai ter que fazer também quando foi aprovado. No próximo vídeo, o que a gente vai fazer? A gente vai fazer a implementação dessa parada. Vamos nessa!

---

← [Preparando testes para place order](../m09-checkout/f323-m09-a13-preparando-testes-para-place-order.md) · [Implementando processamento de pagamento](../m09-checkout/f323-m09-a15-implementando-processamento-de-pagamento.md) →
