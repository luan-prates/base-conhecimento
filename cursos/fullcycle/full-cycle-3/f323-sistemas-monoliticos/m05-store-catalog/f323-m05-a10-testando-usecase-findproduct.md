---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 10
titulo: "Testando UseCase FindProduct"
duracao: "07:13"
status: transcrita
conteudo_id: 8622
video_id: "bbb0a891-4ed7-46e4-9945-26539da86d73"
temas: []
---

# Testando UseCase FindProduct

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Implementando FindAll no ProductRepository](../m05-store-catalog/f323-m05-a09-implementando-findall-no-productrepository.md) · [Finalizando FindProductUseCase](../m05-store-catalog/f323-m05-a11-finalizando-findproductusecase.md) →

## Transcrição

**[00:00]** Agora, meu povo, a gente vai desenvolver mais um caso de uso, né? O nosso caso de uso, no final das contas, é o cara responsável por buscar apenas um produto. Por quê? Porque quem está no catálogo da loja pode estar navegando e ver a lista de todos ou quando ele clica ele pode ver descrição e pode ver apenas os dados de um único produto. Lembrando que tudo que a gente está fazendo aqui, pessoal, são exemplos para mostrar como que dentro de um monolito a gente pode fazer comunicação de forma totalmente desacoplada. Maravilha? Então, vamos nessa, meu povo, vamos nessa. O nosso próximo passo aqui é criar um cara que eu vou chamar de find product, tá?

**[00:48]** Find product aqui pra gente e esse cara aqui ele vai ter que ter um find product GTO, não tem como esquecer, né? Então vamos lá. Vamos lá, find product.gto.ts e nesse nosso GTO, diferente do outro, a gente precisa de input e o input é o nosso produto de forma geral. Então eu vou colocar assim, export interface find product input GTO, legal? Onde aqui a gente vai ter um id que é uma string e eu vou ter que ter um export interface find product output GTO onde a gente vai ter que ter os dados do produto que é name, description e sales price, legal?

**[01:47]** Com isso eu sei os dados de entrada, sei os dados de saída, então eu estou feliz, super contente aqui com os dados do meu GTO. Além disso, o que eu vou querer fazer? Eu vou criar o meu teste, tá? Então eu vou colocar assim, find product.usecase.spec.ts, legal? E esse cara vai ser responsável por nos ajudar a buscar um único produto. Então eu vou fazer o seguinte, eu vou dar const product é igual a new, opa, new product aqui pra gente, legal? Sendo que esse meu new product, o que ele vai ter? Ele vai ter que ter o new id, opa, ele vai ter o name, o description e o sales price aqui pra mim.

**[02:36]** Por que eu estou dizendo isso, galera? Porque eu vou ter que criar um mock aqui pra mim. E eu estou fazendo esse mock exatamente pra me ajudar a trabalhar com o meu use case sem depender do meu repositório. Então eu vou colocar const mock repository é igual a esse cara aqui, vou dar um return e quando eu der um find all, vamos lá, return find all, ele simplesmente vai ser um gest.fn e mais nada, galera. Mas quando nós dermos apenas um find, aí que está a diferença.

**[03:24]** Eu vou dar um mock return value, legal? E esse return value eu vou dar um promise, resolve o meu product aqui. Então o meu mock está bonitão, galera. E agora o que eu preciso fazer simplesmente é utilizar, fazer a implementação do meu teste. Então vamos lá, describe, find a product, use case, unity test, e aqui eu vou colocar como it should find a product aqui pra gente. Como é que vai funcionar esse cara, galera?

**[04:11]** A gente vai precisar do product repository, então vamos lá, const product repository, que vai ser o nosso mock repository, legal? E daí eu estou feliz porque eu vou estar mockando e eu não tenho preocupação. Agora eu vou ter o meu use case, const use case é igual a new find product use case, onde eu vou ter aqui o meu product repository aqui dentro. Meu product repository vem aqui dentro. Lembrando galera que isso aqui não é find all product, é só find product use case. O autocomplete tentou me ajudar, mas não foi dessa vez, tá?

**[05:01]** Porque esse arquivo nem existe ainda. E aqui eu vou dar o meu, eu vou acertar o meu input, então vai const input, nesse meu input eu vou colocar id é igual a 1, porque o nome do meu produto, o id é 1 também. Esse vai ser o dado do meu input. E o meu output vai ser o meu result, onde eu vou passar o input aqui dentro, e agora eu vou esperar algumas coisas. Outra coisa que eu vou esperar é que o meu product repository ponto find, ele tem que ter sido chamado, então eu vou colocar to have been called, legal?

**[05:56]** Então eu espero que esse cara tenha sido chamado, porque ele tem que ter executado a minha função find. E agora eu vou buscar esse camarada aqui pra mim, que vai ser um expect, onde eu tenho result ponto id, id to be 1, o name é product1, description product1, o sales price é esse cara aqui. Então galera, acabamos de fazer o nosso teste, então basicamente eu tenho o meu repositório aqui mocado, eu tenho o meu use case que a gente não implementou ainda, a gente vai passar o input pro use case, e o resultado vai ter que ser esses dados aqui pra gente.

**[06:51]** Lembrando que esse result aqui, ele é o output daquele nosso use case, e esse output ele é puro, ele é só um objeto, ele é um DTO aqui no final das contas, esse result ele é um DTO, legal? Então no próximo vídeo a gente vai ter que botar esse use case pra funcionar, bora lá!

---

← [Implementando FindAll no ProductRepository](../m05-store-catalog/f323-m05-a09-implementando-findall-no-productrepository.md) · [Finalizando FindProductUseCase](../m05-store-catalog/f323-m05-a11-finalizando-findproductusecase.md) →
