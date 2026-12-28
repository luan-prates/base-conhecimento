---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 14
titulo: "Fix dos testes com categories IDs"
duracao: "04:49"
status: transcrita
conteudo_id: 8303
video_id: "79919a5e-cb5e-4986-8e80-5e49ec8b392f"
temas: []
---

# Fix dos testes com categories IDs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Exception no UpdateGenre quando algum ID de categoria for inválido](../m08-use-cases-genre/f336-m08-a13-exception-no-updategenre-quando-algum-id-de.md) · [UpdateGenre não muda as categorias quando é passado null](../m08-use-cases-genre/f336-m08-a15-updategenre-nao-muda-as-categorias-quando-e.md) →

## Transcrição

**[00:00]** Opa! Pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula aqui, a gente vai apenas aí fazer um refactoring, né? Se você rodou ali na última aula, a gente rodou somente os testes que a gente fez, que foi o throw, whenCategoryNotFound e estava tudo certinho, né? Só que aí, também, agora a gente tem um probleminha, né? Os nossos outros dois carinhas que atualizam com CategoryAlgist começaram a dar problema. Vamos ver o porquê que eles começaram a dar problema? Se eu vier aqui e colocar um breakpoint, eu vou dar um deles. Ok, chegamos aqui, então a gente vai passando. Ok, entrou no validate aqui, né? Vou lá.

**[00:52]** E aqui? Se eu vier nesse carinha, ele está nu. Por que ele está nu? Porque o nosso getIdListById, nesses carinhas, a gente não fez o mock. Então, ele não vai retornar nada. Quando a gente não faz o mock, ele retorna nu. E aí, dá o problema. Então, vamos lá no nosso teste novamente. Vou vir aqui no nosso testes. Opa! Na verdade, é application, né? Genre. UpdateGenre, UpdateGenre. Os dois carinhas que estão nos erros são o UpdateAddingCategoryAlgist, né? E UpdateReplacing. Então, são os penúltimos que a gente fez lá embaixo, né? Vamos aqui, DrawingCategory, UpdateGenreReplacing e UpdateGenreAdding.

**[01:39]** A gente vai apenas pegar aqui o mock que a gente fez nesse cara. Na verdade, o mock do CategoryRepository. Cadê? Ah, é. Vou desfazer essa quebra de linha aqui também, não precisa mais dela. E aqui, CategoryRepositoryMock, né? Vou só pegar isso aqui. E vamos aqui em cima. Na verdade, no primeiro, né? E a nossa lista... Cadê a lista? ExempleCategoryList. Essa é a lista que a gente vai passar. Então, aqui, eu vou mockar ele, mockar aqui o nosso CategoryRepositoryMock. Inclusive, eu ainda não defini ele aqui, né? Deixa eu definir. var CategoryRepositoryMock vai ser igual ao nosso fixtureCategoryMock, esse carinha aqui.

**[02:38]** Ok. E ali, no useCase, eu passo esse cara. Beleza. E aí, aqui, eu consigo mockar ele, então. E ele vai retornar o quê? Ele vai retornar a lista, né? Essa lista aqui. ExempleCategoryList. É isso que ele tem que retornar. Ok. Farei a mesma coisa no carinha de baixo também. Deixa eu tirar esse carinha aqui, né? Logo aqui, depois desse primeiro mock, eu faço o mock do Repository da categoria também. Não tem, então vamos lá, vamos criar ele. Mesma coisa. var CategoryRepositoryMock vai ser igual ao nosso opa, na verdade, esse cara aqui, né? Então, eu pego esse carinha e coloco lá.

**[03:27]** Coloco aqui. Engraçado, ele retomou alguma coisa do gênero, né? Mas deu certo. Então, ok. Mockei aqui, passando a ExempleList. ExempleList mesmo. Ok, foi o que eu gerei. Então, agora ele vai retornar, pelo menos, essa ExempleList aqui. Então, é para dar certo agora esses dois carinhas. Vamos rodar. Opa, os dois passaram. E para a gente não ter nenhuma surpresa, vamos rodar todos os testes unitários aqui, só para garantir que está tudo certinho. Beleza, rodou. Tudo bonitinho agora, tudo passando. Então, era isso aí. Apenas a gente focou em rodar os testes ali que a gente fez. E está certo, né? Mas também, na hora que roda todos, alguns outros podem quebrar. E isso é muito bom, porque indica que algo ali estava falhando.

**[04:16]** Na verdade, aqui foi um falso negativo, digamos assim. Não, um falso positivo. Porque, na verdade, era o nosso teste. Era só mocar. Não foi nenhum problema de fluxo ali no software. Beleza. E, bom, nessa aula aqui era isso. Era somente para a gente voltar e fazer tudo rodar belezinha, todos os testes passarem. E na próxima aula, a gente continua com os finalmentes do nosso Update Genre, nosso use case de atualização de gênero. Beleza? Espero que vocês tenham gostado. Muito obrigado por estar comigo mais uma aula. E até a próxima, hein? Abração. Valeu!

---

← [Exception no UpdateGenre quando algum ID de categoria for inválido](../m08-use-cases-genre/f336-m08-a13-exception-no-updategenre-quando-algum-id-de.md) · [UpdateGenre não muda as categorias quando é passado null](../m08-use-cases-genre/f336-m08-a15-updategenre-nao-muda-as-categorias-quando-e.md) →
