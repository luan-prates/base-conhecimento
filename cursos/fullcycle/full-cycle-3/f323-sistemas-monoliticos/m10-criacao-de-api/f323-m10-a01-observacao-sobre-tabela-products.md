---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Criação de API"
aula: 1
titulo: "Observação sobre tabela products"
duracao: ""
status: material
conteudo_id: 11305
video_id: ""
temas: []
---

# Observação sobre tabela products

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Criação de API](f323-m10-criacao-de-api.md)

← [Últimas palavras e desafios](../m09-checkout/f323-m09-a18-ultimas-palavras-e-desafios.md) · [Criação de API](../m10-criacao-de-api/f323-m10-a02-criacao-de-api.md) →

## Conteúdo

Uma vez que usamos o Sequelize neste módulo, tanto a tabela de product de product-adm quando a de store-catalog receberam o mesmo nome em models. Com isto, ao desenvolver o desafio de API, você deve encontrar o erro de inserção de product, pois o ORM criará apenas uma das tabelas e, ao inserir valores de product na tabela, ocorrerá um erro por falta de um campo específico.

Pra solucionar isto, siga as instruções na branch migrations do repositório deste módulo.

[https://github.com/devfullcycle/fc-monolito/tree/migrations](https://github.com/devfullcycle/fc-monolito/tree/migrations)

Obs.: Para os testes de integração, substitua o 'await sequelize.sync({ force = True})' pelo 'await migration.up()' como exemplificado no link abaixo.

[https://github.com/devfullcycle/fc-monolito/blob/386b5a5a4ea1d20a8ba1de56b9babcefab469759/src/test-migrations/product-migrations.spec.ts#L29-L39](https://github.com/devfullcycle/fc-monolito/blob/386b5a5a4ea1d20a8ba1de56b9babcefab469759/src/test-migrations/product-migrations.spec.ts#L29-L39)

---

← [Últimas palavras e desafios](../m09-checkout/f323-m09-a18-ultimas-palavras-e-desafios.md) · [Criação de API](../m10-criacao-de-api/f323-m10-a02-criacao-de-api.md) →
