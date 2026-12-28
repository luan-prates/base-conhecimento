---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 8
titulo: "Caso de uso de pegar uma categoria"
duracao: "01:26"
status: transcrita
conteudo_id: 11564
video_id: "9864dbe5-f422-4657-8ff6-19ded81f19fc"
temas: []
---

# Caso de uso de pegar uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Testes do caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a07-testes-do-caso-de-uso-de-exclusao-de-categoria.md) · [Testes do caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a09-testes-do-caso-de-uso-de-pegar-uma-categoria.md) →

## Transcrição

**[00:00]** Continuamos a acessar aqui o nosso CodeFlix, acessando o catálogo. Agora, vamos para os casos de uso de consulta, que a gente já fez todos de persistência ali. É um CRUD bem simples. E vamos começar pelo simples, que é recuperar uma categoria. Então, bora lá para o nosso VS Code. Ele é bem parecido com o de exclusão. A gente vai ter uma entrada de dados apenas com o ID. Cria-se o UUID passando para o repositório. Se a categoria não existir, lança-se o erro de Not Found para as camadas exteriores saberem que não existe. Se existir, retorna-se os dados. Na saída, nós temos o mesmo resultado da criação e da atualização, que é o ID, o Name, Description, Executive e o Created Yet.

**[00:55]** Então, é um caso de uso também que é muito simples. Depois da gente ver o teste, nós vamos discutir sobre esse Get, esses Outputs que a gente está criando, se não tem uma maneira de fazer uma melhoria aqui. Mas não tem nada além para a gente poder fazer nesse caso de uso de apenas pegar. Então, vamos continuar a nossa saga. É isso aí. Até a próxima!

---

← [Testes do caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a07-testes-do-caso-de-uso-de-exclusao-de-categoria.md) · [Testes do caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a09-testes-do-caso-de-uso-de-pegar-uma-categoria.md) →
