---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 11
titulo: "Testando retorno de um product"
duracao: "06:01"
status: transcrita
conteudo_id: 9266
video_id: "0a626e6b-1438-4af0-8d38-7e4206ab948c"
temas: []
---

# Testando retorno de um product

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Implementando getProduct](../m09-checkout/f323-m09-a10-implementando-getproduct.md) · [Preparando transação para ser processada](../m09-checkout/f323-m09-a12-preparando-transacao-para-ser-processada.md) →

## Transcrição

**[00:00]** Pessoal, o seguinte, tudo o que a gente fez agora aqui é pra ele dar um product not found, porém, contudo, todavia entretanto, a gente tem que ver como que é o comportamento caso ele encontre o produto, né? A gente fez ele não encontrar, agora a gente tem que fazer encontrar, então essa parada é diferente. Então, it should return a product, beleza, e agora a gente tem que começar a trabalhar. Primeira coisa, nós vamos mudar aquele mock que a gente fez, né? Então, eu vou colocar mockCatalogPassage é igual a, e a gente vai colocar agora o find.gest.fn, opa, quer dizer, find, dois pontos, gest.fn, ponto mock, resolvedValue, e aqui a gente vai colocar, vamos lá, id é zero, o name é product zero, o price, o description é igual a product zero description, e o salesPrice é zero, e ele terminou esse nosso mock agora aqui.

**[01:22]** Então, com isso, agora, quando ele dá um getProduct pra gente, né, quando ele dá um find, chamando o getProduct, a gente vai receber esse produto, a gente não vai mais receber que não encontrou nenhum produto, legal? Então, vamos novamente com aquela parada, né? A gente vai forçar, a gente vai colocar esse PlaceOrderUseCase, passando o CatalogFaçade aqui pra gente, e nós vamos dar o nosso primeiro expect, né? Então, o nosso primeiro expect vai ser assim, await, expect, PlaceOrderUseCase, vamos ver se ele ajudou aqui, PlaceOrderUseCase, getProduct, passando zero, resolvesToEqual, e aqui eu vou criar um novo produto, newProduct, tá?

**[02:14]** Então, esse aí é o nosso grande ponto, e esse nosso newProduct, ele vai receber um camarada aqui, né, que vai ser o nosso newId, opa, fiz besteira, vamos lá, ele vai receber um id, que é igual a um newId, que é igual a zero, esse cara aqui. Depois disso, ele vai receber um name, um description, e um salesPrice, que é igual a zero aqui pra gente, e depois disso que ele fizer, a gente tem mais esse cara.

**[03:00]** Então, esse é o nosso primeiro expect aqui pra gente, legal? E outra coisa que eu quero fazer com esse meu expect vai ser o seguinte, eu quero garantir que esse cara foi chamado realmente, então eu vou dar um expect, mockCatalogFindToHaveBeenCalledOneTime, legal? Então, se isso aqui funcionar, eu tô mega feliz. Tem uma coisa me incomodando, galera, e eu vou falar pra vocês o que é, o meu auto, o meu camarada aqui que faz a validação automática não tá, validação automática não, o meu, o meu, o cara que faz a indentação tá errado, então provavelmente eu tô tendo algum problema com indentação aqui pra gente, tá?

**[04:03]** E provavelmente deve ser porque, deixa eu olhar o que pode ser, await, expect, é duro galera quando a gente tem um monte, um monte, um monte de chaves, né? Esse cara aqui, esse cara aqui, ele tem um expect, chamou uma vez, depois a gente chama esse cara, e depois eu chamo esse cara aqui, deixa eu só remover esse cara aqui pra ver se ele tá indentando certo, e ele já não tava indentando certo. Então, deixa eu só colocar aqui, galera.

**[05:05]** Vamos lá. It should, depois em tese é esse cara aqui, que é o que ele não tá terminando. Galera, eu vou fazer o seguinte, eu prometo pra vocês, esse código eu não vou mexer, mas a gente está com problema de indentação, tá? Então assim que eu parar esse vídeo, eu vou ajustar o problema de indentação, no próximo vídeo eu falo pra vocês, só pra gente não ficar perdendo tempo com essa coisa boba aqui, tá? Mas alguma chave, em algum lugar que tá vacilando aqui, eu não quero que vocês percam tempo olhando pra isso, fechou?

**[05:57]** Então até o nosso próximo vídeo pra gente ver isso aqui funcionando.

---

← [Implementando getProduct](../m09-checkout/f323-m09-a10-implementando-getproduct.md) · [Preparando transação para ser processada](../m09-checkout/f323-m09-a12-preparando-transacao-para-ser-processada.md) →
