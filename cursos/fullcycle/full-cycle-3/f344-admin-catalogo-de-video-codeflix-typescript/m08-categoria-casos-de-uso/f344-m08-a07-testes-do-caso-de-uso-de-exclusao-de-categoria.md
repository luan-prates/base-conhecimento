---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 7
titulo: "Testes do caso de uso de exclusão de categoria"
duracao: "03:08"
status: transcrita
conteudo_id: 11563
video_id: "7ec69c0d-be01-40db-9f75-bf5bc79c85b3"
temas: []
---

# Testes do caso de uso de exclusão de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a06-caso-de-uso-de-exclusao-de-categoria.md) · [Caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a08-caso-de-uso-de-pegar-uma-categoria.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui no nosso CodeFlips, assistindo o catálogo. Agora vamos ver os testes de unidade, também de integração do caso de uso de exclusão. É mais do que a gente já viu aqui também, então, bora lá. Para a nossa ideia, vamos pegar primeiro aqui o caso de uso. A gente tem um caso de uso com método execute, que recebe o repositório, cria ali o UID e faz a exclusão. Então, o que a gente tem que testar aqui é se ele está retornando o notified, apenas para a gente poder consolidar. Pode testar aquela parte de lançar um invalid UID. E eu tenho que testar, de fato, se excluiu. O mais importante aqui, tanto na parte de unidade com repositório e memória, principalmente com banco de dados utilizando ali o SQLite, se de fato excluiu, a gente vai ter que bater de novo após a exclusão para ver se o registro não existe.

**[01:00]** Então, começando pelo repositório, melhor, pelo teste de unidade, a gente vai criar ali o use case, cria o repositório em memória, aquele mesmo teste do update, verifica ali se eu passar um UID válido ou invalid UID, not found se o UID válido for passado, mas ele não representar uma categoria lá no banco, e a gente faz a exclusão. Então, cria aqui uma categoria, inclusive eu até criei aqui diretamente dessa forma, poderia ter utilizado o terceiro builder, passei o UID, então, lá em items, eu tenho que ter agora zero. Beleza, esse teste também, esses testes aqui já passaram, todos os dois. No caso de integração, a gente faz ali o início do repositório com o SQLite, passa ali a consulta passando um UID que é válido, mas que não representa uma categoria, e a gente usa o reject to throw, porque é a promessa, e eu quero ver se é um not found error.

**[02:04]** Foi de bola. E aí, vem aqui o teste mesmo da exclusão. Então, aqui eu estou criando com o terceiro builder, passo o insert, está chamando para poder inserir de fato, chamei a exclusão, e eu tenho que bater lá de novo. Inclusive, aqui, quanto menos a gente começar a utilizar SQLite, é melhor. Aqui seria muito melhor a gente fazer um find by ID. Inclusive, até daria para poder fazer isso aqui assim, await, expect. Aí, eu passo. Exatamente, o co-pilot é sensacional. Eu passo aqui a promessa, chamo resolves to be nul, que é isso que vai ter que acontecer.

**[02:54]** Foi de bola. Então, já aconteceu, temos os dois também. É tudo que a gente já viu aqui, então, a gente vai repassando para poder focar apenas em coisas mais novas. Então, vamos continuar essa saga. É isso aí, e até a próxima.

---

← [Caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a06-caso-de-uso-de-exclusao-de-categoria.md) · [Caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a08-caso-de-uso-de-pegar-uma-categoria.md) →
