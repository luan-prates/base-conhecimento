---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 11
titulo: "UpdateGenre com IsActive opcional"
duracao: "04:26"
status: transcrita
conteudo_id: 8300
video_id: "7ad030fd-a2a2-43c0-b7db-7a718d437794"
temas: []
---

# UpdateGenre com IsActive opcional

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Casos de exception do UpdateGenre](../m08-use-cases-genre/f336-m08-a10-casos-de-exception-do-updategenre.md) · [UpdateGenre com categorias relacionadas](../m08-use-cases-genre/f336-m08-a12-updategenre-com-categorias-relacionadas.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E conforme eu falei na última aula, nessa aula aqui a gente vai fazer a questão de que eu não necessariamente preciso passar o isActive no input do meu useCase, né? Se eu não passar, o useCase entende que eu não quero alterar. Então, ele mantém o isActive do meu agregado conforme já estava antes, ok? Então, eu passo somente o name e aí ele vai acabar alterando apenas o name e deixando o isActive conforme estava antes. Na verdade, eu acho até que a maneira como a gente fez ali, verificando se era nu, ele já vai ter esse comportamento. Mas vamos fazer o teste aí pra gente ver se realmente vai ter esse comportamento, beleza? Então, vamos lá. Esse update, eu vou pegar lá o primeiro update que vai ser bem parecido com ele.

**[00:45]** Com esse daqui eu faço todas as verificações, ok? Deixa eu pegar esse carinha aqui. Belezinha, eu vou ver aqui. Esse carinha vai ser o update. UpdateGeneralOnlyName. Esse cara, na verdade, vai fazer um Theory. Por quê? Porque eu vou passar um que é isActiveTrue, um que é isActiveFalse. E aí eu vou trabalhar, eu consigo ver os dois cenários, né? Como que ele ficou. Pra garantir também que ele, poxa, ah, era falso, continuou falso, mas na verdade foi sorte porque sempre vai ficar falso, né? Então, aí a gente trabalha com as duas possibilidades aí, né? Então, eu vou pôr aqui um booleano, isActive.

**[01:32]** E aqui vamos passar um InlineData. InlineDataTrue. E um InlineDataFalse. InlineDataFalse. Ok. A gente vai recebendo aqui o isActive. Aqui no meu GetIsInputGeneral, eu vou passar aqui o isActive. Esse carinha aqui. Na verdade, eu vou criar um parâmetro isActive. E aí eu passo aqui o isActive. Ok? Tá reclamando porque de fato não tem ainda esse parâmetro? Vamos criar ele aqui. Ok? Então, aqui eu vou agora receber um parâmetro também, né? Vamos ver se dá certo assim. Aqui vai ser um booleano, isActive.

**[02:19]** E, na verdade, esse booleano vai ser NULL. E por depois ele vai ser NULL. Ok? Então, aqui eu vou fazer o quê? Eu vou fazer isActive ou GetRandomBoolean. Ou seja, se o isActive for NULL, ele vai executar e pegar o valor do GetRandomBoolean. Ok? Então, beleza. Está certo, tranquilo. A gente recebe o isActive e já faz aqui, né? Deixa eu só ver aqui o nosso teste. Se é assim mesmo que está. Ok. Assim mesmo. Então, lá no final, na verdade, aqui no meu input, eu não vou passar o isActive. Vou deixar somente o name e o id.

**[03:05]** E lá no finalzinho eu quero que o isActive aqui se mantenha o que veio lá no começo. isActive. Ok? Porque o que veio no começo aqui é o que ele gerou, né? Exemplo de erro, eu passei aqui pra dentro, então ele gerou. Ativo ou não ativo, de acordo com o que eu passei aqui. E eu espero que ele se mantenha, né? Eu vou dar um update, somente passando o nome, e eu espero que se mantenha. Vamos ver se isso aqui vai dar certo. É esse carinha aqui, tem os dois, tanto True quanto False. Vamos rodar. Ah, é perfeito. O comportamento que a gente precisa já até está sendo feito, né?

**[03:51]** Se eu venho aqui no UpdateGeneral, esse comportamento está acontecendo por causa dessa linha aqui, né? Eu já verifico se é Null. Então, na verdade, pra ele entrar aqui, não pode ser Null. Então, se ele é Null, ele nem altera nada. Ele somente salva. Então, está certinho aí. O que a gente precisava era isso e já está acontecendo. Mais um teste aí feito. Nas próximas aulas, a gente entra ali na parte do relacionamento com categorias, que a gente ainda não fez nada aqui sobre relacionamento, né? Nas próximas aulas, a gente faz os testes certinhos e as implementações. Beleza? Bom, muito obrigado por estar comigo mais nessa aula e até a próxima, hein? Abração. Valeu!

---

← [Casos de exception do UpdateGenre](../m08-use-cases-genre/f336-m08-a10-casos-de-exception-do-updategenre.md) · [UpdateGenre com categorias relacionadas](../m08-use-cases-genre/f336-m08-a12-updategenre-com-categorias-relacionadas.md) →
