---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 10
titulo: "Implementando getProduct"
duracao: "04:55"
status: transcrita
conteudo_id: 9265
video_id: "4a07f5ca-f8aa-41a0-adc7-357cd5fed9cc"
temas: []
---

# Implementando getProduct

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Criando teste de getProduct](../m09-checkout/f323-m09-a09-criando-teste-de-getproduct.md) · [Testando retorno de um product](../m09-checkout/f323-m09-a11-testando-retorno-de-um-product.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos fazer o seguinte, a gente tem que implementar esse nosso GetProduct lá no PlaceOrderUseCase, tá? Olhando aqui, esse errinho aqui que ele dá, se você olhar ele está falando que não existe esse GetProduct lá no PlaceOrderUseCase, por isso que ele está bravo aqui com a gente, tá? Então o que nós vamos fazer? Nós vamos implementar e ver se esse errinho sai daqui, fechou? Então vamos lá galera, eu vou criar aqui um método, tá? Que é o nosso GetProduct e ele vai ser um método privado, tá? Igual esse esquema aqui que a gente fez no ValidateProduct, tá? Então eu vou colocar aqui, ó, private async GetProduct e aqui eu vou passar um ProductID que vai ser uma String e que vai retornar aqui pra gente mais uma Promise e essa Promise, opa, que esse cara já está adiantando aqui, e essa Promise aqui pra gente vai ser um Product aqui, de uma forma ou de outra, legal?

**[01:11]** Então isso aqui é um ponto importante aqui pra gente, tá? E agora o que nós vamos fazer? Eu vou criar const Product é igual a await Dis.Product, opa, Dis.CatalogFaçade.Find e aqui a gente vai passar o nosso id 2.ProductID, tá? Nós não temos o CatalogFaçade aqui pra gente, né? Então o que eu vou fazer? Eu vou ter que retornar esse cara aqui, ó. Então eu vou colocar aqui, private CatalogFaçade deixa ele importar aqui, CatalogFaçadeInterface, como é que é o nome desse cara? É o nosso Catalog é StoreCatalogInterface, provavelmente, é StoreCatalogInterface StoreCatalogInterface e aqui ele vai entrar como Catalog, ou seja, o nosso construtor vai entrar como CatalogFaçade, que vai ser o nosso StoreCatalogInterface aqui pra gente e que vai ter o CatalogInterface aqui pra gente. Então quando a gente chegar aqui embaixo vai tá um pouco melhor esse cara aqui. Esse Product aqui que eu tô chamando, deixa eu ver qual Product que é

**[02:54]** que eu tô utilizando. Esse cara ele não tá usando e deixa eu ver qual Product que a gente tá olhando aqui pra ele, tá? Porque ele tem que ser do Product ADM aqui pra gente, né? O Product que ele tem que pegar no nosso Product do nosso Domain, que é esse cara aqui, né? É do Domain mesmo, que é esse cara aqui. Então isso tá certo aqui, não tamo ruim. Fechou galera, agora que a gente tem esse nosso cara como GetProduct, o que a gente vai fazer? A gente vai verificar. Se a gente não tiver um Product, a gente dá um ProductNotFound. Se a gente tiver, eu vou criar um ProductProps aqui pra gente, um objeto somente pra gente retornar, que é o ID, dois pontos, New ID. E aqui a gente vai passar o Product.ID pro cara aqui.

**[04:01]** Show? Depois eu tenho o Name, Product.Name, Description, Product.Description, SalesPrice é o nosso SalesPrice aqui pra mim. E aqui depois que eu fiz isso, eu vou dar um return Product igual a ProductProps. E a gente já tem agora o nosso GetProduct aqui pra gente. E agora aquele errinho chato sumiu daqui. Eu vou rodar esse cara e vamos ver se ele passa. Passou! Um teste a menos. Vamos tacar o pau, porque tem mais coisa ainda pra gente fazer. Vamos lá galera. Eu sei que é maçante, mas é assim galera, desenvolver com teste é assim. E graças a Deus que a gente tem um teste, porque a gente consegue garantir que a parada está funcionando.

---

← [Criando teste de getProduct](../m09-checkout/f323-m09-a09-criando-teste-de-getproduct.md) · [Testando retorno de um product](../m09-checkout/f323-m09-a11-testando-retorno-de-um-product.md) →
