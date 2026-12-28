---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 8
titulo: "Testes integrados do método findById do gateway de categoria"
duracao: "03:45"
status: transcrita
conteudo_id: 11175
video_id: "c1a5d726-4e2a-4b6f-844a-a8f481d71401"
temas: []
---

# Testes integrados do método findById do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Implementando o método delete do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a07-implementando-o-metodo-delete-do-gateway-de.md) · [Implementando o método findById do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a09-implementando-o-metodo-findbyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula, e na aula de hoje a gente vai fazer o PDB, o testezinho do GetById, a gente já testou o Delete, já testamos o Save, e agora é o nosso GetById. Então bora lá, eu já estou aqui com a minha classe de teste aberta, e o que eu vou fazer é basicamente isso aqui, vou fazer um copy dos de baixo e vamos trabalhar em cima deles. Então o primeiro aqui, que era o do Delete, a gente vai mudar para GetById, ShouldRetrieveIt. Então a gente está aqui, instanciando, persistindo, garantindo que está no banco, e aí a gente vai chamar aqui o FindById, não é Get, é FindById, e o nosso FindById retorna um optional que a gente tem certeza de que ele deve estar no banco, então por isso a gente vai ignorar o nosso optional, então GetOutput, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output,

**[01:40]** Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Output, Out Aqui é o final var, actual, output, hum, tá, deixa eu só ver se ele tá indo pro certo, mas enfim, é indiferente, não faz sentido nenhum isso aqui que eu tava querendo fazer, era só pra testar a assinatura do método Isso aqui que é o que importa, né, que é o nosso findById, ele vai retornar, e aí agora a gente vai verificar que acerte true, isEmpty, show de bola É, bom, não vou rodar o teste aqui, vamos rodar, vai, TDD precisa ser seguido, então, vou rodar o teste aqui, a gente vai ver os dois falhando, esse, não, esse aqui de baixo não vai falhar, né, obviamente, porque, mentira, vai falhar porque não tá implementado, né, mas não falharia, a lógica estaria ok de fato, mas ok, então os dois falharam por unsupported, e na próxima aula a gente faz essa implementaçãozinha aí

**[03:40]** Espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Implementando o método delete do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a07-implementando-o-metodo-delete-do-gateway-de.md) · [Implementando o método findById do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a09-implementando-o-metodo-findbyid-do-gateway-de.md) →
