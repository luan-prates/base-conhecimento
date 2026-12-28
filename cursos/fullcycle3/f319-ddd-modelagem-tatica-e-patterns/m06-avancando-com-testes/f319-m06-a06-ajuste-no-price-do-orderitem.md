---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Avançando com testes"
aula: 6
titulo: "Ajuste no price do OrderItem"
duracao: ""
status: material
conteudo_id: 9864
video_id: ""
temas: []
---

# Ajuste no price do OrderItem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Avançando com testes](f319-m06-avancando-com-testes.md)

← [Criando classe Product](../m06-avancando-com-testes/f319-m06-a05-criando-classe-product.md) · [Relacionando Item com Product](../m06-avancando-com-testes/f319-m06-a07-relacionando-item-com-product.md) →

## Conteúdo

Olá Devs,

Para a aula "Relacionando Item com Product", foi necessário corrigir o método get price do OrderItem, pois, multiplicando o price com a quantidade estava gerando inconsistência em alguns testes.

Deste modo, o price ficou assim:

` get price(): number {
 return this._price;
 }`

E criamos o método orderItemTotal, que ficou assim:

` orderItemTotal(): number {
 return this._price * this._quantity;
 }`

 E pra relacionar com a classe Order, a função total passa a ficar da seguinte maneira:

` total(): number {
 return this._items.reduce((acc, item) => acc + item.orderItemTotal(), 0);
 }`

Deste modo, os preços unitário são retornados com sucesso.

---

← [Criando classe Product](../m06-avancando-com-testes/f319-m06-a05-criando-classe-product.md) · [Relacionando Item com Product](../m06-avancando-com-testes/f319-m06-a07-relacionando-item-com-product.md) →
