---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 25
titulo: "Testando a busca textual do ListGenres"
duracao: "06:56"
status: transcrita
conteudo_id: 8815
video_id: "77c3d103-f961-4f0a-bd96-5703dd18cad3"
temas: []
---

# Testando a busca textual do ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Testando a paginação do ListGenrtes](../m10-genres-api-interface-adapters/f336-m10-a24-testando-a-paginacao-do-listgenrtes.md) · [Testando a Ordenação do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a26-testando-a-ordenacao-do-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na sala que a gente vai dar para segmento, né, e a gente vai partir para a busca textual aí do nosso endpoint de ListGeneral. Beleza, aqui tá o que a gente já fez, né, o Empty, o Paginated e o List. Então agora vamos partir para a busca textual. Na busca textual, a gente pode pegar esse mesmo cara aqui, de exemplo. Na verdade esse não, né, esse aqui é o WithRelations. Ah, na verdade eu tava fazendo aquele Refractoring, né, acabei abrindo um outro arquivo aqui. Deixa eu fechar tudo e vamos lá para aquele teste em específico. Ok. Ah, eu tava fazendo o Refractoring que eu havia falado, né, eu fiz e comentei no código, adicionando o Disposable em todos os testes.

**[00:46]** Bom, vamos lá então, esse carinha aqui é o Paginated, né. E aí a gente pode novamente pegar uma boa base no nosso Integration que a gente fez aqui, né, da Application, General e ListGenerals. E aqui nesse cara a gente fez o teste da questão da nossa busca textual, né. Então a gente pode usar ela até aqui mesmo, quer ver? ListGenerals Paginated, Return Empty when Empty, Ok, Search by Text. Esse carinha aqui, esse carinha ficou bem legal, a gente pode até aproveitar essa mesma amostra de dados aqui. Aqui também a gente vai pegar esse carinha. Aqui Get Example Categories, a gente não precisa das Categories, né, a gente precisa do Get Example ListGenerals by Names.

**[01:36]** Eu não sei se a gente já tem lá, mas vamos fazer o teste. E aqui também eu preciso desses caras. Ok, então, bora lá para o nosso ListGenerals API. Então a gente vai gerar uma cópia desse carinha aqui, o ListPaginated, a gente pode utilizar ele mesmo aqui para gerar um novo. Ok, que vai ser na verdade o List, na verdade o Search, né, não precisa do List. Search by Text, Ok, Search by Text, and Search by Text. Ok, então aqui eu peguei os parâmetros, eu coloquei aqui os parâmetros. Aqui eu peguei também os nossos inline data, vamos colocá-los. Ok. E aqui, a maneira como gera esse carinha, eu também peguei ali do nosso teste de integração, né.

**[02:26]** Então vamos lá, que é esse cara aqui. Perfeito. É, realmente não tem o Get Example ListGenerals by Names, então vamos lá no nosso teste de integração e vamos copiar esse cara. E a gente pode usar ele, colocar ele. Na verdade eu acho que ele é bem específico desse cara aqui, então a gente nem precisa. A gente vai, colocamos ele bem específico dessa fixture. Ok, eu vou copiar esse carinha aqui. Vou voltar, vou voltar a nossa fixture. Opa, esse cara aqui. Ah, parece que agora apareceu que tem, então acho que ele tem sim. Ah, perfeito, perfeito, parece que tem sim. Os demais aqui, continua seguindo aquela ordem que a gente havia feito no outro.

**[03:13]** Ah, menino, desculpa, desculpa. Esse aqui é o Get Example ListGenerals by Names, mas é do teste de integração. É esse aqui que é o que a gente precisa fazer, que é o do nosso API. Realmente não tem não, perdão. Então vamos lá. Aqui, ah, e o cara que eu falava, continua seguindo ali o número de páginas, na verdade a página que eu vou buscar, o número de itens por página, o tanto que eu espero, né, e o total que deve vir. Ok, então vamos ver aqui no fixture. Nesse cara aqui, a gente... Vamos lá, esse cara, né. Aqui na fixture, a gente não tem nada, a gente vai criar o nosso novo carinha aí que a gente copiou. Esse cara aqui. Vamos trazer esses caras todos, o list, Domain Entity a gente não tem, como geral, né.

**[04:04]** Então vamos trazer aqui também o link. E vamos trazer o Domain Entity aqui. Pega esse cara, CodeFlixCatalog, só que ao invés de um string aqui, já vai pro Domain. Domain.Entity. E aqui vai ser o alias, Domain Entity. Ok. E perfeito, então, em tese ele está buscando certinho os exemplos com os nomes que eu passei. Ok? Porque assim eu consigo verificar a nossa busca baseada nos nomes. Vamos ver aqui. Esse teste aqui, né. Ok, aqui o string search, vamos passar o search pro nosso input.

**[04:51]** Vamos passar o search pro nosso input. Vamos ver aqui. Input.Search Vai ser igual o nosso search aqui. Ok. Aqui também eu tenho, né, o nosso expectedQuantityItemsReturns. Esse daqui eu vou substituir por esse cara. Esse aqui é o que eu espero que retorne, né, então é o que vem dentro do data. E o outro é o que eu espero, expectedQuantityTotalItems, né, que ele me traga como sendo total. Porque agora não vai ter todos, né, somente os que se respeitam aquela busca. E é isso. Por ora, vamos... Ah, na verdade aqui precisava mesmo desse cara. Vamos ver então se vai passar esse teste. Vamos aqui, colocar pra rodar.

**[05:47]** Vamos ver. O teste tá um pouquinho lento, eu acho que é o meu container aqui que tá demandando um pouco. Eu ativei o Kubernetes nele, agora tá um pouquinho lento. Mas tá tranquilo, acho que já já vai rodar esse carinha. Vamos lá. Passou, passou. Passando também, passando. E bom, aparentemente todos passaram. Então perfeito, tudo passando, tudo belezinha. E na próxima aula, então, a gente parte aí também pra questão da ordenação. E aí a gente vai fazer bem parecido.

**[06:33]** A gente vai pegar uma base do que a gente fez ali no teste de integração, verificar. E aí depois, por fim, na última aula desse módulo, desse capítulo, na verdade, a gente parte ali pra fazer o nosso teste e verificar os relacionamentos. E aí a gente mata o nosso último endpoint e mata também todo o fluxo relacionado ao gema. Beleza? Muito obrigado por estar comigo e até a próxima aula. Abração, valeu!

---

← [Testando a paginação do ListGenrtes](../m10-genres-api-interface-adapters/f336-m10-a24-testando-a-paginacao-do-listgenrtes.md) · [Testando a Ordenação do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a26-testando-a-ordenacao-do-listgenres.md) →
