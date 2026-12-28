---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 8
titulo: "Implementando verificação de stock"
duracao: "05:00"
status: transcrita
conteudo_id: 9263
video_id: "8ca90494-28b3-4c48-9151-8c45af480491"
temas: []
---

# Implementando verificação de stock

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Testando método de verificação do produto](../m09-checkout/f323-m09-a07-testando-metodo-de-verificacao-do-produto.md) · [Criando teste de getProduct](../m09-checkout/f323-m09-a09-criando-teste-de-getproduct.md) →

## Transcrição

**[00:00]** Bom galera, no vídeo anterior, o que a gente fez? A gente botou esse cara aqui pra gente testar. Acho que a grande sacada aqui é que conforme a gente vai mocando, ele faz uma chamada de estoque. A gente quer saber quantas vezes isso foi chamado, somente para garantir que está sendo chamado mesmo aquele método aqui no nosso use case. Agora que a gente tem essa informação, o que eu vou fazer? Nesse validateProduct, eu vou fazer aquela chamada para verificar e checar o estoque quando a gente tem o ponto. Então, o que eu vou fazer assim? Eu vou colocar um for, const p of input.products. Show de bola?

**[00:47]** E aqui, o que eu vou fazer vai ser o seguinte, eu vou falar const product é igual a await this.productFacade, a gente tem que adicionar esse cara ainda, .checkStock, legal? E esse meu checkStock, o que que ele vai ter no final das contas? O productId e o p.productId. Prontinho, agora que eu fiz isso, eu vou fazer a pergunta, if product.stock for menor ou igual a zero, por algum motivo, o que que nós vamos fazer? Nós vamos retornar aquela mensagem, throw new error, daí a gente coloca product, o productId is not available in stock, aqui pra gente, e depois terminamos essa parada. Agora tem esse productFacade, se a gente subir aqui em cima, a gente tem productFacade, nós não temos o nosso productFacade, que a gente vai precisar. Então, o que que eu vou fazer? Eu vou colocar um private, underline productFacade, que é o produto.adm.Facade.interface, legal? E esse nosso this, ele vai fazer a mesma coisa, que o nosso this.productFacade é igual a o nosso

**[02:35]** produto.adm.Facade, aqui pra gente. Não, pera um pouquinho, que eu acho que eu fiz uma besteirinha, pera aí. O nosso productFacade recebe, e aqui no construtor, ele vai receber o nosso product.adm.Facade, aqui pra gente. Tem mais alguma coisa que a gente precisa fazer? Bom, no nosso construtor, ele está recebendo aqui, no final das contas, a necessidade de receber o nosso productFacade aqui. Então, product.adm.Facade.interface, e aqui ele vai receber o productFacade, era isso que estava dando ruim, productFacade. Então, com isso aqui, o que que vai acontecer? Quando a gente der um checkstock aqui embaixo, ele não vai mais reclamar, porque ele tem a interface que a gente está trabalhando. Nada, nada diferente do que a gente já fez até hoje, só estou injetando o nosso productFacade agora aqui. Bom, com isso, o que eu vou fazer? Eu vou testar toda essa parte aqui, validateProductMethod, e vamos ver o que a gente tem de resultado. E passou de cara, hein? Passou de cara. Então, eu estou feliz e contente,

**[04:20]** porque agora a gente conseguiu validar o nosso produto, tanto o stock quanto o validateProduct. Se você gosta bastante de clean code, o que você pode fazer é estripar esse pedaço daqui e criar um validateStock, checkstock, e grudar esse cara. Dá pra fazer isso, tá? Deixo aí pra você como melhoria, mas de uma forma geral, a gente conseguiu testar esse pedaço. A gente vai ter que ainda recuperar produto, tem todo um ritual aqui que a gente tem que seguir, mas de forma geral, os nossos testes, eles estão dando em ordem. Então, vamos nessa, até o nosso próximo vídeo.

---

← [Testando método de verificação do produto](../m09-checkout/f323-m09-a07-testando-metodo-de-verificacao-do-produto.md) · [Criando teste de getProduct](../m09-checkout/f323-m09-a09-criando-teste-de-getproduct.md) →
