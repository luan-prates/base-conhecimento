---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 8
titulo: "Criando o caso de uso de listagem de categoria"
duracao: "05:15"
status: transcrita
conteudo_id: 11003
video_id: "7c15a32f-d85b-44e2-a28e-308a5d415957"
temas: []
---

# Criando o caso de uso de listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Testes do caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a07-testes-do-caso-de-uso-de-listagem-de-categoria.md) · [Atualizando a classe pagination](../m04-agregado-de-categoria/f334-m04-a09-atualizando-a-classe-pagination.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. Na aula passada a gente fez aqui o TDD, ainda está com um problema de compilação, então na aula de hoje a gente vai fazer de fato a implementação. Então vamos deixar aqui a parte de teste, vou deixar esse teste aberto, mas a gente vai focar aqui, category-list, alt-insert, java-class, list, category-output, ele na verdade não é um java-class, é um java-record e ele vai ter aqui string id e string name, já é suficiente, não precisa de muita coisa, então o que eu estou imaginando aqui, estamos criando a API do catálogo de vídeo, na listagem, imagina no Netflix por exemplo, você vai listar as categorias, não precisa de muita coisa, normalmente não vai ter descrição da categoria, então id e nome então é isso que a gente vai devolver aqui, vamos criar um factory method amigo, a gente chamou de from, final, category, category, return new list, a category id, a category.name inclusive o nosso foi category, tem tudo isso aqui, mas se a gente não for usar a description por exemplo, não valeria a pena ter esse cara indexado, tem que pensar nisso, mas ok, então já temos o nosso output, agora a gente vai inserir o list

**[01:51]** category-use-case, list category-use-case, perfeito, então a gente vai começar aqui a estendendo de use-case, ele recebe category-search-query e devolve um pagination de list-category-output, deixa eu calapsar aqui para a gente conseguir focar no centro da tela, vamos adicionar aqui com a ajuda do nosso querido amigo id, private-final, category-gateway, id de constructor-parameter, final, e aqui, a gente já conhece bem esse cara aqui beleza, então o que a gente vai fazer aqui, super simples, list.category-gateway.findAllAQuery, vamos renomear aqui o parâmetro, final, map depois, vamos mapear a lista de categoria para uma lista de category-output passando o nosso método from aqui com o método reference se a gente vir aqui agora, vamos ver o que quebrou, tá bom, perfeito, é o seguinte, o que acontece, o nosso pagination, ele está assim, mas na verdade ele não é para estar assim, na verdade o pagination ele mudou

**[03:44]** ele mudou, agora ele é da seguinte maneira, não, na verdade é o seguinte, vamos deixar assim, a gente vai corrigir os testes, e na próxima aula eu mudo com vocês para ficar uma aula isolada, mas por que que ele mudou? porque o front-end estava diferente, lá no admin do catálogo que a gente andou trabalhando, o front-end já estava diferente, a assinatura do php estava diferente da que eu criei na do java, e aí a gente tem um módulo extra lá do admin para fazer esses ajustes, não sei se já foi pro ar, mas vai em breve, dá uma olhada lá no último módulo que é, não lembro como ficou o nome, mas é correções, é, integração com front-end, uma parada assim, que é até uma coisa legal de você ver na prática, porque acontece muito no mercado, as vezes o front-end sai fazendo uma parada, o back-end sai fazendo outra parada, e quando vai fazer, a integração dá essas dicas aí, dá esses desencontros mas ó, vamos então, com o pagination do jeito que está, ele vai funcionar, e aí na próxima aula eu corrijo o pagination para ficar já compliance com o que é esperado, então é isso aí, passou, espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Testes do caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a07-testes-do-caso-de-uso-de-listagem-de-categoria.md) · [Atualizando a classe pagination](../m04-agregado-de-categoria/f334-m04-a09-atualizando-a-classe-pagination.md) →
