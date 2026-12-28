---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 44
titulo: "Implementando o novo método do repositório de categoria"
duracao: "05:42"
status: transcrita
conteudo_id: 8668
video_id: "ae0996df-6394-4918-bdd5-8eddb0cc9a06"
temas: []
---

# Implementando o novo método do repositório de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste do novo método do repositório de categoria](../m09-genres-infra-interface-adapters/f336-m09-a43-teste-do-novo-metodo-do-repositorio-de-categoria.md) · [Teste do Refactoring do useCase ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a45-teste-do-refactoring-do-usecase-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula a gente escreveu aqui o nosso novo teste, né? A gente está testando o nosso CategoryRepository e a gente criou um ListByID nele. E claro, esse teste não está rodando, né? Se eu vier aqui no... A nossa InfraCategoryRepository, vai ter o carinha novo aqui. Na verdade, tem vários aqui que não estão rodando. Mas bom, se eu tentar rodar, ele vai reclamar primeiro aqui, né? Porque não vai nem compilar, né? Esse cara não existe, como que vai compilar? Então, bora lá. Realmente não existe, né? E vamos lá nesse carinha então. Vou dar um F12 aqui pra gente nesse cara. CategoryRepository, F12. Esse cara aqui a gente vai implementar.

**[00:45]** Porém, pra gente implementar aqui, primeiramente a gente vai ter que fazer a implementação. Na verdade, fazer a declaração desse cara, né? Na nossa interface. A gente até já tem um GetIDsListByIDs. A gente vai ter algo parecido agora. Que vai ser o Get... Na verdade, não... Ah, bom, vamos seguir o padrão então, né? Aqui eu tenho o GetIDs, eu vou ter um GetListByIDs. Aí vai ficar mais legal. E esse cara vai retornar a própria category. E vamos dar o nome aí no nosso teste. Só pra gente manter o padrão igual a gente fez nesse aqui então. Vamos lá, colocar o nome assim. Boa. E esse cara aqui, eu vou fazer igual aqui. Bom, vai receber uma lista de Gids aqui, vai receber uma lista de Gids também.

**[01:30]** E o CancellationToken, verdade. O CancellationToken eu acabei, né? Ignorando ele aqui, mas a gente precisa passar. CancellationToken.9 Beleza. Ok, então vamos lá. Vou só fazer aqui pra ficar um pouco mais fácil a leitura na virtual. Beleza, criei esse cara. Então agora o nosso repositório ali provavelmente ele já vai estar reclamando, né? Se eu venho, se eu voar nele. Vamos lá. Aqui, né? Vamos na nossa infra, EF, os repositórios estão aqui. CategoryRepository, ele já vai reclamar aqui que eu não implementei. Ou pelo menos era, né?

**[02:15]** Bom, tá reclamando, então vamos implementar esse cara. Ok, cadê? Onde ele implementou? Aqui. Esse carinha aqui, né? Eu até já tenho um aqui em cima, que eu fiz trazendo os IDs por IDs mesmo. Eu vou até pegar esse cara, que vai ser algo bem parecido com ele que a gente vai fazer agora, né? A gente quer trazer as categorias, né? Referente àqueles IDs que eu passei. Então eu passei alguns IDs. Categories, has no tracking, ok. Where? Category. IDsContains, beleza. E aqui, em vez de dar o Select, eu só vou dar o ToList mesmo. ToListAsync. Então ele já vai retornar... Opa, aqui também eu aviso o que é isso, né? Beleza. Ele vai retornar as próprias categorias, né? Ele não vai retornar esse daqui, eu dei um Select, só que ele vai retornar somente o ID.

**[03:02]** Mas esse aqui vai retornar as próprias categorias, então tá tranquilo. Bom, em tese é isso. Então vamos voltar no nosso teste pra ver se agora tá bonitinho. Ele tá reclamando desse cara. CategoriesToGetDoesNotExistInCurrentContext. Bom, aqui, CategoriesExistToGet. Ah, tá. Só acabei mudando o nome, né? Bom, beleza. Agora sim tá ok. Então vem aqui o teste. Agora eu entendo se esses caras vão rodar. O teste que eu fiz aqui é o... Genre, cadê? Get, get, get. Ah, será que eu não pus o nome certo aqui? ListByIds, né, na verdade. Vamos procurar aqui. ListByIds. Esse cara aqui é o que a gente fez agora. Vamos tentar rodar pra ver se vai bater. Então o que ele vai fazer? Ele vai bater com alguns IDs aqui, que ele pegou randomicamente.

**[03:49]** E vai ver se tá certinho batendo com o que veio da... Com a categoria que veio da nossa ListByIds. Então vamos lá. Bom, parece que passou. Eu vou colocar um breakpoint aqui só pra gente ver o que realmente rolou ali. Vamos rodar novamente. ListByIds, debug. E ok. Bom, chegou até aqui. Vamos ver o que ele vai retornar. Vou passar aqui com F10. Belezinha. Categorize. Ele vai me retornar três categorias. Vamos ver aqui quantas eu passei pra ele retornar. Foram três, de fato. Três aleatórias. Ele me retornou bonitinho as três categorias aqui.

**[04:36]** Opa, na verdade esse cara... Aqui, né? Me retornou as três aqui. Bonitinhas, completas. Beleza. E deixa ele rodar. Ele vai fazer todos os meus passos certos aqui. E ao final, passou, né? Vamos só rodar todos aqui, porque está... Alguns aqui estão azulzinhos, como se não estivessem rodados. Vamos rodar tudo pra gente ver se está tudo passando aí. Beleza, tudo passando bonitinho. Bom, implementado aí o nosso novo método, né? Que é esse nosso GetListByIds. Que vai retornar as categorias de uma lista de ids dada ali. E na próxima aula a gente vai partir pra um refactoring ali do nosso UseCase. Porque a gente vai precisar usar esse cara. Esse cara vai fazer parte da agregação. A gente vai bater, trazer os gêneros. Aí os gêneros que têm ids de categorias relacionadas.

**[05:22]** A gente vai usar esses ids de categorias relacionadas pra bater no nosso GetListByIds aí do CategoryRepository. Pra depois ali no nosso UseCase a gente agregar as informações e retornar certinho. Na próxima aula a gente vai fazer mais sentido aí. Beleza? Bom, espero que vocês tenham gostado. Muito obrigado por estar comigo e até a próxima aula. Abração. Valeu.

---

← [Teste do novo método do repositório de categoria](../m09-genres-infra-interface-adapters/f336-m09-a43-teste-do-novo-metodo-do-repositorio-de-categoria.md) · [Teste do Refactoring do useCase ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a45-teste-do-refactoring-do-usecase-listgenres.md) →
