---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 5
titulo: "Implementando o GetGenre do GenreRepository"
duracao: "04:47"
status: transcrita
conteudo_id: 8389
video_id: "0ba04f39-ac5d-477d-95eb-d721692c2443"
temas: []
---

# Implementando o GetGenre do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste do GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a04-teste-do-getgenre-do-genrerepository.md) · [Implementando o NotFound do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a06-implementando-o-notfound-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E vamos lá para a implementação do nosso teste. A gente fez o teste aqui, que não está passando, que é o nosso get do general repository, e agora vamos implementar de fato ele. Então, eu vou vir aqui no nosso infra, né, infra.beta.entryframer, e a gente já tem o nosso general repository aqui, general repository, e nele a gente tem o get, só que a gente está dando um throw. O NotImplemented, né, NotImplementedException. O que a gente vai fazer, vou passar esse carinha para cima. Ok, o insert a gente já criou aqui, insert. Agora a gente vai, de fato, trabalhar com esse cara. Então, aqui no get, o que eu farei primeiro vai ser, de fato, buscar o item que a gente está buscando.

**[00:52]** Então, eu vou fazer aqui, var camera igual a, aqui eu já tenho o meu general, então vai ser underline general, general.find, vou dar um find ali, find async, e vou passar o nosso id que a gente está buscando, vai ser o id, vai ser o id. Ok, vou dar um await aqui, await. Aqui também, na verdade, eu tenho que falar que é async, né. Async, só dar um espacinho aqui, ok. Busquei o general, então, aqui o que eu faço, uma vez que ele trouxe o general, é, tem a parte do nu, mas isso a gente vai fazer no próximo passo, né, porque o nosso teste a gente não está verificando se é nu, a gente está só verificando mesmo se ele está trazendo certinho.

**[01:42]** Então, aqui ele vai trazer, belezinha. O próximo passo a gente parte para o cenário de erro, aí a gente vai fazer o teste primeiro, ok. E aí, uma vez que ele trouxe aqui, o que eu preciso fazer é, eu preciso verificar, né, trazer também os id das categorias relacionadas, né. Então, o que a gente faz aqui também vai ser, var category ids igual, eu também tenho o meu general categories, nesse carinha eu vou dar um where, eu vou procurar todos aonde a nossa relação ela tem um general id, né, um general id igual ao id desse general aqui. Eu vou até colocar aqui já como general, general.id, ok. Eu vou dar um where aqui, né, procurar.

**[02:34]** E aí, quando eu encontrar as relações que tem esse general id, eu vou dar um select, exatamente isso, eu vou dar um select aqui no category id e ponto toList, toListAsync, beleza. Dar um await aqui, await, ok. E aqui ao final, então, o que eu vou fazer vai ser, category ids, ponto forEach, para cada um eu vou executar o meu general.addCategory. E ok, isso vai trazer todas as categorias. Vamos ver se agora o teste vai passar, bonitinho. Vamos lá. Opa, deu algum erro, vamos ver o que.

**[03:27]** Ah, verdade, né, tenho que retornar, return general. Eu fiz tudo e não retornei o general, então, realmente. Ok, agora sim vamos testar. Vamos lá, vai rodar. E passou, né, ou seja, realmente ele foi e trouxe o general certinho, se eu vier aqui no meu teste, né, general repository test, então significa que ele trouxe o general certinho, trouxe as categorias certinhas, conseguiu interagir, ver que as categorias eram realmente as categorias que eu passei, usar ids das categorias, trouxe também o name, createdGest, tudo certinho, exatamente como foi o general que a gente cadastrou, né.

**[04:15]** E aqui a gente fez até com um carinha diferente, né, a gente criou um novo dbContext para garantir que não estava em cache, então está rolando aí, deu certinho o nosso teste do get também. E na próxima aula a gente parte para fazer a questão do, e se não existir naquele general? Se eu der um get no general que não existe? Como a gente viu no outro repositório que a gente fez, no category repository, tem que dar um exception, um exception not found, que é o que a gente vai fazer na próxima aula. Beleza? Bom, espero que vocês tenham gostado, muito obrigado por estar comigo mais uma aula e até a próxima, hein, abração, valeu!

---

← [Teste do GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a04-teste-do-getgenre-do-genrerepository.md) · [Implementando o NotFound do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a06-implementando-o-notfound-do-genrerepository.md) →
