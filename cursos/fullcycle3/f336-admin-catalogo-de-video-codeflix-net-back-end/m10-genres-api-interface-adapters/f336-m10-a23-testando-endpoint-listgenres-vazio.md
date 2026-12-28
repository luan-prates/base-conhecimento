---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 23
titulo: "Testando endpoint ListGenres vazio"
duracao: "02:31"
status: transcrita
conteudo_id: 8813
video_id: "6a378953-fbbf-42c8-85fa-040f886668ab"
temas: []
---

# Testando endpoint ListGenres vazio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Implementando o endpoint ListGenres](../m10-genres-api-interface-adapters/f336-m10-a22-implementando-o-endpoint-listgenres.md) · [Testando a paginação do ListGenrtes](../m10-genres-api-interface-adapters/f336-m10-a24-testando-a-paginacao-do-listgenrtes.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui a gente vai apenas fazer o teste, né? Bom, e se estiver vazio? Se estiver vazio, tem que retornar vazio também, né? Então, vai ser apenas esse teste que a gente já fez em vários outros endpoints, né? Só pra evitar que retorne qualquer tipo de SF, ou criar algum erro quando estiver vazio. Só pra garantir que quando estiver vazio, retorna vazio mesmo. Ok? Então, a gente vai chamar esse carinha aqui de empty. Empty quando não existiu. Empty when there are no items.

**[00:51]** Vazio quando não existir itens, né? Quando não haver itens. Melhor, né? Fica mais descritivo. Apenas empty ficaria ruim. Então, eu não vou colocar itens, né? Vou deixar aquele listado da mesma maneira. Seguindo aqui. Vai listar. E aí eu preciso testar o mera e o data, né? Esses caras realmente não vão retornar nulo. O mera total eu espero que seja zero. Esses carinhas aqui podem continuar, mas também a gente já testou ali em cima, então nem vou testar novamente aqui. O data.count eu também espero que seja zero. Ok? E aqui nem tenho que eu iterar, né? Já que vai ser os dois zeros. Ok. Bom, vamos ver.

**[01:36]** Esse teste aqui vai ser bem rápido. Só pra gente garantir esse comportamento. Quando não tiver nada, realmente retorna vazio. Opa! Deu algum probleminha aqui. The name.exampleGenres. Opa! Verdade. Se eu colocar aqui 15, né? Vou lá e bato ali novamente. Vamos ver. Opa! Perfeito. Passamos também. Então, quando está vazio também retorna vazio. A gente já está testando aí. Belezinha. Ok? E essa aula vai ser apenas esse teste mesmo, né? Só pra próxima gente focar no próximo teste ali que vai ser o de paginação.

**[02:21]** Beleza? Bom, até lá então. Muito obrigado e abração. Valeu!

---

← [Implementando o endpoint ListGenres](../m10-genres-api-interface-adapters/f336-m10-a22-implementando-o-endpoint-listgenres.md) · [Testando a paginação do ListGenrtes](../m10-genres-api-interface-adapters/f336-m10-a24-testando-a-paginacao-do-listgenrtes.md) →
