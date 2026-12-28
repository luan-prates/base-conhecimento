---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 23
titulo: "Implementando a busca ordenada do Search no GenreRepository"
duracao: "03:52"
status: transcrita
conteudo_id: 8511
video_id: "b5841ec7-e999-4434-a5e1-8cbca4bbed86"
temas: []
---

# Implementando a busca ordenada do Search no GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste da busca ordenada do Search do Genre Repository](../m09-genres-infra-interface-adapters/f336-m09-a22-teste-da-busca-ordenada-do-search-do-genre.md) · [Setup do teste do use case GetGenre](../m09-genres-infra-interface-adapters/f336-m09-a24-setup-do-teste-do-use-case-getgenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui a gente vai dar prosseguimento, né? A nossa busca ordenada, que a gente fez aqui o teste. Tá passando, na verdade o teste tá rodando, mas não tá passando os testes, né? E a gente vai implementar esse cara. E novamente, né? A gente vai pegar uma base aqui no nosso Category, que a gente já fez. Vamos lá, então. Vou botar aqui no .df, nos nossos repositórios. Vou pegar aqui o nosso Category. E lá embaixo eu fiz aqui, né? Um eCarryAble, o AddOrderToCarry. A gente vai pegar esse carinha aqui. Dá pra você ver. E esse carinha, a gente tá colocando ele quando? Logo aqui, eu pego o nosso Category, né? AsNoTracking, e dou um AddOrderCarry, que vai ser uma das primeiras coisas que eu vou fazer, antes mesmo de eu fazer o restante.

**[00:51]** Ok? Então vamos voltar aqui. Vamos agora, de fato, no nosso general repositor. E eu vou pegar a base ali do que a gente fez no Category. Vou botar aqui. Ok. Pegar essa base aqui pra gente. ECarryAbleCategory, AddOrderToCarry. Porém, aqui, eCarryAble, eGeneral. Ok, eGeneral. Aqui também, eGeneral. OrderProperties, eOrder. Esses caras se mantêm. E eu vou fazer isso aqui, né? Selar, ok. Vai seguir igual, até parecido com o que a gente fez ali no teste, né? Então, se for NAME e ASCII, então eu vou dar o OrderByName. E, então, por ID. Se for NAME e DESCII, OrderByName. E, então, o ID também.

**[01:37]** Ok? EID, ASCII, DESCII, Category. Na verdade, CreatedAt, né? CreatedAt, CreatedAt no descendente e no ascendente, aqui. E, bom, perfeito. Então, na verdade, a gente acabou que não precisou mudar nada, né? Do que a gente já tinha ali, que serviu pras duas entidades. Porque elas têm propriedades um pouco parecidas. Ok? E o que eu farei aqui, no nosso teste, no nosso search, é logo aqui, antes de eu continuar, né? Eu vou dar um Carry, Carry igual AddOrderToCarry. Esse AddOrderToCarry, o que eu farei? Primeiro, eu passo a Carry, que é realmente essa Carry que eu já estou. Logo na sequência, eu passo o OrderProperties, que vai vindo o Input.Order, né?

**[02:25]** .Order Opa, na verdade, o OrderBy. E o último, que é o SearchOrder, que vai vir do Input.Order, né? Que é a ordem. Ok? Então, bom, é isso aí que a gente coloca a ordenação. Vamos só verificar, então, se vai dar certinho esse cara desse jeito. Vamos lá. Opa, na verdade, é só essa que eu quero rodar. E vamos ver se ele vai bater. Bom, passou. Realmente. Adicionando aqui esse método para adicionar na nossa Carry as questões de ordenação, já está tudo batendo certinho. Então, logo que entra aqui, eu faço só o cálculo de ponto que eu vou dar o skip.

**[03:11]** Pega a Carry. Primeiro, eu faço aqui a Carry, né? Eu adiciono a ordenação para ela. E depois rodo. Belezinha. Ok? Bom, é isso, então, para a gente fazer a ordenação. Então, a gente fechou também o nosso General Repository, né? Pelo menos o básico aí dele. Se a gente precisar de mais algo, a gente volta aqui. Mas, pelo menos, o que a gente entende ali que são os Use Cases principais, o que a gente precisava para executar os Use Cases que a gente já tem, a gente fez. Bonitinho. Ok? E, nas próximas aulas, a gente parte, então, para o teste de integração dos Use Cases. Beleza? A gente fechou, então, aí o nosso General Repository. Bom, muito obrigado por estar comigo aí. Espero que você tenha gostado das aulas. E até a próxima, hein? Abração. Valeu!

---

← [Teste da busca ordenada do Search do Genre Repository](../m09-genres-infra-interface-adapters/f336-m09-a22-teste-da-busca-ordenada-do-search-do-genre.md) · [Setup do teste do use case GetGenre](../m09-genres-infra-interface-adapters/f336-m09-a24-setup-do-teste-do-use-case-getgenre.md) →
