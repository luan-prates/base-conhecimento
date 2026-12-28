---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 9
titulo: "Atualizando a classe pagination"
duracao: "03:28"
status: transcrita
conteudo_id: 11004
video_id: "917b3963-1c89-400c-a28d-b4d34090367f"
temas: []
---

# Atualizando a classe pagination

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Criando o caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a08-criando-o-caso-de-uso-de-listagem-de-categoria.md) · [Testes do caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a10-testes-do-caso-de-uso-de-delete-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai corrigir a assinatura do nosso método pagination, como eu mencionei na última aula, a gente fez um módulo extra lá no único serviço admin do catálogo, que é um módulo de integração de ajustes, de integração do front-end com o back-end, então a gente rodou o front-end do back-end, vimos tudo que estava quebrado, vimos a experiência funcionando e corrigimos esses detalhes, e aí um dos detalhes era a assinatura do pagination, vamos até a nossa classe pagination e já vamos corrigir, porque ela veio errada, ela veio a versão antiga pra cá.

**[00:48]** O que que a gente vai mudar aqui de diferente, na verdade é o seguinte, deixa eu ir até lá, vamos trabalhar aqui, pagination, alt insert, metadata, e a gente vai trabalhar com o metadata e o pagination, no metadata ele também é um record class, e aí esses caras aqui vão ficar no metadata, e a gente vai mapear o metadata aqui como meta, e aí esse cara sai, o itens também não é itens mais, é data, data, data, e aqui simplesmente meadata, e aí o que que a gente vai fazer pra ficar mais interessante, pra não quebrar tudo, é que no caso a gente só tem uma única chamada, mas é bacana pra facilitar, a gente pode usar sobrecarga de construtores, então aqui a gente vai passar um new meta, e a gente vai receber os caras do meta aqui nesse nosso construtor, current page, papapá, e também um claro né, o list de t, data aqui, aí a gente vai fazer o proxy pra cá, e setar o data aqui, perfeito, é current page per page total, não é só pra ver aqui, current page per page total, tá certinho, opa, é control F4, legal, agora é o seguinte, vamos

**[02:33]** lá no teste, e a gente vai corrigir aquele teste que a gente acabou de fazer, listagem, aqui então é dentro de meta, meta, meta, data, na verdade aqui nem é data né, itens count, vamos colocar aqui meta.total, e aqui a gente vai, opa, aqui é data, e data, show de bola, vamos rodar o teste de novo aqui, passou com sucesso, e agora a gente tem o pagination da forma correta, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando o caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a08-criando-o-caso-de-uso-de-listagem-de-categoria.md) · [Testes do caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a10-testes-do-caso-de-uso-de-delete-de-categoria.md) →
