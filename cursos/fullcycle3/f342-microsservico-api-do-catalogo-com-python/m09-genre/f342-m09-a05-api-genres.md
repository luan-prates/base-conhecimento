---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Genre"
aula: 5
titulo: "API genres"
duracao: "03:10"
status: transcrita
conteudo_id: 15030
video_id: "528b5c40-cae9-40fe-8b29-cd462006275c"
temas: []
---

# API genres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Genre](f342-m09-genre.md)

← [ElasticsearchGenreRepository pt.1](../m09-genre/f342-m09-a04-elasticsearchgenrerepository-pt-1.md) · [Discussão sobre relacionamento entre gêneros e categorias](../m09-genre/f342-m09-a06-discussao-sobre-relacionamento-entre-generos-e.md) →

## Transcrição

**[00:00]** Agora, pessoal, para criar a nossa API, veja só, a gente mais uma vez vai copiar um desses caras aqui, no caso, estou copiando o castMemberRouter, tá bom? Vou copiar e vou trocar para o genreRouter. E aí, não sei se você já está utilizando esse padrão ou não, mas basicamente você cria, né, esse router aqui, essa rota, que foi como eu fiz os outros, e depois importa ele lá. E aqui eu só tenho que atualizar, claro, todas as referências a gênero, ou melhor, a castMember para gênero. Então, na verdade, aqui vai ser um genre, perfeito? Vamos importar ele. Ótimo, só estou atualizando os importes aqui e vamos ver o que mais. Elasticsearch não é mais castMemberRepository, agora é genreRepository. Na verdade, o certo é esse repositório ser o mais genérico, tá bom? O GeneralRepository. Estava até errado no outro lá.

**[00:45]** E aí, na dependência, ou melhor, no método que você está passando a dependência para ele, buscando a dependência, aí sim esse método pode retornar ao menos abstrato, né? Que seria o Elasticsearch, no nosso caso. Então, aqui é claro que vai ser GetGeneralRepository. E a gente vai ter que implementar essa função, vamos lá em dependencies copiar esse rapaz aqui e get genre repository, que retorna um genre repository e aqui no nosso caso é a implementação utilizando Elasticsearch tá bom? E é claro que a gente tem que importar tudo isso, importa aqui também e aí aqui nas nossas dependencies a gente provavelmente tem que importar peraí, já está importado o Elasticsearch, perfeito Vamos voltar para o Genre Router GetCastMember não existe mais, na verdade é o GetGenreRepository Perfeito Então aqui a gente não está mais dependendo Melhor, a gente está dependendo agora do GenreRepository O sort, a gente sabe que é o GenreSortableFields Vamos importar e aqui o padrão é genreSortableFields perfeito, tem mais alguma coisa para atualizar aqui o retorno é uma lista output de gênero, e é claro que o useCase aqui não é mais listCastMember mas é listGender e aqui a mesma coisa, listGenderInput e no nosso caso, o Input Ele tem tudo já aqui padronizado Está vindo tudo desse Common E aqui esse Sort, que está sendo passado também A partir do Gender Sortable Fields Que é o único campo que não é comum Entre eles. Então com isso a gente já tem A nossa API pronta E só falta a gente registrá-la Lá no nosso Main Vamos aqui no nosso Main Você vai ver a mesma coisa falta a gente registrá-la lá no nosso main, vamos aqui no nosso main, você vai ver a mesma

**[02:27]** coisa que a gente fez aqui ó, includeRouter, eu só vou adicionar o genreRoute, router na verdade né, e aqui o prefixo eu quero utilizar o generous, e aí vamos import? Genre Router, import Router as Genre Router. Prontinho, e agora se tudo der certo, vamos rodar nossa API, localhost, categorias está funcionando, vamos ver o generous que acontece, olha só que legal, já tá, deixa eu aumentar aqui para gente, a nossa API já tá funcionando, aqui ó, o drama e o romance estou vindo aqui e claro categorias por enquanto tá vazio mas a gente já já vai resolver isso

---

← [ElasticsearchGenreRepository pt.1](../m09-genre/f342-m09-a04-elasticsearchgenrerepository-pt-1.md) · [Discussão sobre relacionamento entre gêneros e categorias](../m09-genre/f342-m09-a06-discussao-sobre-relacionamento-entre-generos-e.md) →
