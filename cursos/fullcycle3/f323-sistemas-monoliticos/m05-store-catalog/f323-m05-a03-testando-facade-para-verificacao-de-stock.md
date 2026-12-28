---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 3
titulo: "Testando facade para verificação de stock"
duracao: "03:49"
status: transcrita
conteudo_id: 8615
video_id: "f683bc8b-cf11-4091-bbb9-264c0c32e32c"
temas: []
---

# Testando facade para verificação de stock

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Implementando CheckStockUseCase](../m05-store-catalog/f323-m05-a02-implementando-checkstockusecase.md) · [Criando entidade Product](../m05-store-catalog/f323-m05-a04-criando-entidade-product.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, o que a gente fez? Nós implementamos aqui a nossa verificação de estoque, mas a gente sabe que tudo que a gente está fazendo é através de façades, então isso aí vai nos ajudar a deixar o nosso módulo cada vez mais desacoplado, legal? Então o que eu quero fazer aqui no final das contas? Eu quero, nesse módulo aqui, já utilizando as nossas façades, eu vou fazer o seguinte ponto. Eu vou duplicar esse cara aqui e eu vou dar um should check a product stock, legal?

**[00:56]** Então a primeira coisa que eu vou fazer aqui é criar um novo produto, legal? Então estoque 10 e estou feliz, legal? Agora ao invés de eu dar um find dessa forma aqui, o que eu quero fazer? Eu quero chamar a minha façade para que eu consiga trabalhar a minha verificação. Então nesse nosso caso aqui, eu vou fazer o seguinte, eu vou dar um const result igual a await e um check stock aqui para mim. E esse check stock eu vou passar aqui o nosso product id aqui, que vai ser 1, que foi exatamente o produto que a gente adicionou.

**[01:44]** E agora esse resultado aqui vai ter que ser o seguinte, expect result.id.result, é esse cara mesmo, result.productid vai ter que ser o input id e o nosso estoque tem que ser igual ao nosso estoque. Se a gente conseguir fazer isso, significa que qualquer pessoa que for utilizar o nosso módulo e for chamar essa nossa façade, vai conseguir trabalhar sem ao menos ter a mínima ideia de como que a gente está fazendo isso por trás dos panos, legal? Então o que eu vou fazer agora aqui, vou rodar o meu teste e vamos ver se essa parada funciona. Funcionou!

**[02:31]** Então agora eu realmente estou feliz, porque agora nós finalizamos esse nosso módulo aqui. E esse nosso módulo, o que tem de diferencial nesse cara aqui? Esse cara, ele simplesmente está pronto para uso. A gente consegue adicionar produtos, a gente consegue verificar o estoque do produto. Então esse cara está totalmente desacoplado, se em algum momento a gente precisasse quebrar ele em microserviços, a gente pegaria ele e conseguiria utilizar com uma facilidade muito maior. Ou eventualmente, se a gente quisesse mudar o que está acontecendo por trás da façade, quem estiver usando a façade jamais iria conseguir perceber o que está rolando agora aqui.

**[03:19]** Maravilha? Nos próximos vídeos a gente vai continuar fazendo o que? Trabalhando com outros módulos. A gente precisa desenvolver outros módulos aqui, obviamente de uma forma bem rápida, bem simples, para que o importante de tudo o que a gente está vendo aqui nesse módulo de sistemas monolíticos é conseguir entender essa comunicação e esse principal desacoplamento. Maravilha? Grande abraço e até o nosso próximo vídeo.

---

← [Implementando CheckStockUseCase](../m05-store-catalog/f323-m05-a02-implementando-checkstockusecase.md) · [Criando entidade Product](../m05-store-catalog/f323-m05-a04-criando-entidade-product.md) →
