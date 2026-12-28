---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 5
titulo: "Implementando teste do FindAllProducts Usecase"
duracao: "09:16"
status: transcrita
conteudo_id: 8617
video_id: "b6a073be-e35e-434d-a53f-fc88b8c19ea3"
temas: []
---

# Implementando teste do FindAllProducts Usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Criando entidade Product](../m05-store-catalog/f323-m05-a04-criando-entidade-product.md) · [Implementando FindAllProducts UseCase](../m05-store-catalog/f323-m05-a06-implementando-findallproducts-usecase.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente tem o domínio da parada, o que nós vamos fazer? Nós vamos criar o nosso use case, tá? Esse use case vai ser muito claro aqui, o nosso use case vai listar todos os nossos produtos e a gente vai ter um outro use case para pegar apenas os detalhes de um único produto, legal? Então isso aqui para a gente vai ser bastante importante. Então o que eu vou fazer? Eu vou criar uma pasta aqui chamada de use case, tá? Dentro dessa pasta use case eu vou criar uma pasta chamada de find all products, legal? E dentro dessa pasta aqui eu vou criar quem?

**[00:47]** O meu DTO. Vou começar pelo meu DTO aqui então, tá bom. Então eu vou colocar assim, opa, find all products.dto.ts, legal? E agora aqui eu vou dar um export interface e eu vou colocar assim, find all products DTO, onde eu vou ter aqui uma lista de produtos, né? Então eu vou colocar, eu vou ter um products, legal? E nesse meu products aqui eu vou ter um ID, um name, um description e eu vou ter também aqui o meu sales price, legal? Lembrando que esse produto aqui é uma listagem de produtos, porque eu posso ter diversos produtos aqui, ok?

**[01:40]** Resolvido o problema de DTO, eu vou criar agora aqui o meu find all products.usecase.spec.ts, que são os nossos testes no final das contas. Sem teste, galera, não dá pra viver nesse mundo, tá? Então a gente quer brincar um pouco, porque a gente não tem necessariamente inclusive uma gateway, né? Ou seja, o que é um gateway? Um gateway é um contrato que a gente tem pra ter acesso a dados externos, tá? Nesse caso um gateway pode ser um repositório, por exemplo, legal? Então vamos só definir rapidinho esse gateway aqui pra mim? Então vamos lá, eu vou colocar aqui gateway, e dentro desse nosso gateway aqui eu vou colocar o seguinte.

**[02:33]** Eu vou colocar assim ó, vou colocar product.gateway.ts, e esse meu gateway aqui, o que ele vai ser aqui? Um export default interface, e eu vou chamar esse cara aqui de product gateway aqui pra mim, e esse product gateway, ele vai ter um find all, onde ele vai retornar uma lista de produtos aqui pra mim, legal? E ele vai ter o que também? Um find só, eu vou chamar só um find onde ele recebe um ID e retorna um product. E esse product que ele vai receber é a nossa entidade product aqui.

**[03:23]** Eu vou chamar esse gateway aqui product. Ah, não tá bom, vou deixar dessa forma aqui. Então tô feliz, tô contente, tenho o meu gateway, o meu contrato que eu vou trabalhar aqui pra mim. Então vamos pensar agora aqui no use case, galera? O nosso use case, primeiramente, ele vai ter que trazer, a gente vai fazer uma listagem de todos os produtos. Pra gente fazer uma listagem de todos os produtos, eu vou mocar isso, ou seja, eu vou fazer algo pra enganar como se eu tivesse acesso ao repositório pra fazer listagem. Algo que a gente já fez, né? Então vou colocar const product é igual a new product aqui pra mim, legal?

**[04:15]** E nesse meu product aqui, eu vou ter no final das contas um ID, que é um new ID aqui, né? Bonitão. Eu vou ter o meu name, o meu description, o meu sales price, tá? Aqui pra mim. E perceba, galera, eu não tenho um estoque, não tenho nada disso, porque a perspectiva que eu tenho agora aqui é somente no meu catálogo. Vou ter aqui também o meu const product to, que vai ser new product, vamos lá, product to, sales price, maravilha.

**[05:00]** E aqui eu vou criar o meu mock, tá? Então eu vou colocar assim, const mock repository, tá? E nesse meu mock repository, adivinha o que eu vou retornar? Eu tenho que retornar o find, porque o meu repositório, o meu gateway aqui, o que que ele faz? Ele tem que ter esse método aqui também, senão não vai rolar, legal? E eu tenho o find all, o meu find all é o cara que eu vou trabalhar, por quê? Porque aqui eu tenho que retornar os meus dados, então eu vou colocar mock return value, cadê você? E aqui eu vou ter que dar um promise.resolve product1 e product2, maravilha.

**[05:55]** Com isso aqui, galera, eu tô super feliz, porque no final das contas eu já tenho o meu mock e agora basta eu criar o meu teste bonitão. Então o meu teste vai ser da seguinte forma, describe, tá? Eu vou colocar find all products use case unit test, legal? E aqui no final das contas, eu vou fazer o seguinte, eu vou colocar it should find all products, vai ser async, e tô feliz, describe, tá escrito errado.

**[06:45]** E agora aqui, galera, o que que eu vou fazer? Eu vou ter um product repository, que vai ser igual ao nosso mock repository, fingindo que é um repositório, legal? Agora eu vou ter meu use case const, use case é igual a new find all products use case, lembrando, esse cara não existe ainda, a gente vai ter que implementar, legal? E o resultado desse cara aqui, vai ser um execute, lembrando que a gente não tem dit ou de entrada aqui, porque não tem nenhum parâmetro, se a gente fosse trabalhar com paginação ou qualquer coisa desse tipo aí teria, mas no nosso caso a gente tá fazendo apenas um exemplo, tá?

**[07:37]** E agora eu vou dar os nossos expect, legal? Então a primeira coisa que eu vou dar um expect aqui, é que o meu product repository ponto find all, ele tem que ser chamado, to have been called, legal? Porque esse cara aqui, ele tem que ter sido chamado dentro desse nosso execute, a gente tem que ter pelo menos dois produtos aqui, né? Então eu vou dar um expect, result.products.length to be true, legal?

**[08:22]** E agora a coisa tem que ficar mais simples, que é expect result.products e o meu product zero ponto id ponto value, não é só ponto id, né? Ele tem que ser um, o name tem que ser um, o description, o sales price, vamos lá, e eu tô feliz. Basicamente é isso que a gente vai ter que testar agora aqui, meu povo. O grande problema, realmente, é que a gente não implementou o nosso use case.

**[09:10]** Então no próximo vídeo vamos implementar a nossa classe para garantir que está tudo funcionando. Vamos nessa!

---

← [Criando entidade Product](../m05-store-catalog/f323-m05-a04-criando-entidade-product.md) · [Implementando FindAllProducts UseCase](../m05-store-catalog/f323-m05-a06-implementando-findallproducts-usecase.md) →
