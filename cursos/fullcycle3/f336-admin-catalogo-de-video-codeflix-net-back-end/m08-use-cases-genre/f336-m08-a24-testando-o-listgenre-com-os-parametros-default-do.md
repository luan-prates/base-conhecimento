---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 24
titulo: "Testando o ListGenre com os parâmetros default do input"
duracao: "04:58"
status: transcrita
conteudo_id: 8383
video_id: "9dc967aa-e186-4a3b-95c2-91a8e2ddb788"
temas: []
---

# Testando o ListGenre com os parâmetros default do input

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [ListGenre deve retornar uma lista vazia quando o repositório retorna vazio](../m08-use-cases-genre/f336-m08-a23-listgenre-deve-retornar-uma-lista-vazia-quando-o.md) · [Recapitulando](../m08-use-cases-genre/f336-m08-a25-recapitulando.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento com os testes do nosso ListGenerals. E agora um teste legal de a gente fazer é verificar se os valores de default estão ok. Por exemplo, se eu faço aqui um search... Cadê o nosso search aqui? O ListGenerals. Se eu faço o ListGenerals... Ah, perdona. No handle, na verdade, que a gente vai receber o input. Se eu passo o handle passando um input que eu não passei nada pra ele, um input vazio, o que eu espero? Eu espero que ele assuma alguns valores de default. O número da página vai ser 1, é a primeira página. Se eu não passo o número de itens por página, eu quero que ele retorne 15, que seja 15 itens por página. Se eu não passo um texto pra busca textual, eu quero que ele entenda que seja sem busca.

**[00:45]** Seja ali uma string vazia, coisinhas assim. Então a gente vai fazer um teste pra verificar esses valores de default. Beleza. Então vamos pegar esse carinha aqui. Vamos duplicar ele. Ele serve de base pro nosso teste. E aqui eu vou por ListUsingTheFullInputValues. ListUsingTheFullInputValues. Ele está usando os valores de default do input. Ok, então. O input aqui, eu já não quero mais ter o input aqui. Por que que eu vou fazer? Na hora que eu for usar o input, eu vou só fazer um new useCase. E aí a gente tem o nosso machinery.input. E ele, eu não vou passar nada pra ele. Então esse é um construtor vazio, que inclusive não foi implementado ainda.

**[01:34]** A currentPage aqui, isso aqui eu não vou nem testar, porque aqui não faz sentido. Mas eu vou colocar aqui alguns valores de full. Total aqui pode ser zero até. Não quero muita complexidade não. Por que esses outros testes a gente já testou. Então eu vou querer só saber se o output aqui, OutputPageShouldBe... Na verdade, nenhum desses aqui eu não vou querer não. E eu vou querer verificar somente o que chegou lá no meu repositório, no search do meu repositório. E o que eu quero que tenha chegado, como eu não passei nada aqui, nenhum parâmetro, não dá pra eu fazer assim. Eu vou verificar direto passando o número aqui. Então se eu não passei nada, eu quero que a página seja a primeira página. Se eu não passei nada também no perPage, eu quero que ele desfinhe por página. Se eu não passei nada na busca, eu quero que chegue lá uma busca vazia.

**[02:20]** Se eu também não passei nada no orderBy, eu quero que chegue lá sem nome de campo pro orderBy. E se eu não passei nada no order, eu quero que ele ordene por ordem ascendente, ordem crescente. Perfeito, é isso que eu quero. Então eu venho aqui, vamos ver se roda o teste, já não vai rodar, porque a gente sabe que aqui tem um carinha que não existe ainda, esse nosso constructor vazio não existe. Vamos lá nele. Então como eu quero os valores de full, eu vou fazer o seguinte. Quando eu não passar nada... Na verdade, eu vou fazer até diferente. Vou fazer isso aqui, vou dar o default para os nossos campos. O default desse cara é 15, o default desse cara aqui é um string vazia, o default desse cara é um string vazia também, e o default desse cara vai ser o nosso enum.ask.

**[03:10]** E assim, por exemplo, eu poderia fazer um constructor vazio aqui? Poderia. Mas aí também eu poderia acabar que se eu passo esses dois, esse restante aqui não entraria no constructor vazio, ele sairia aqui e acabaria ficando nulo, poderia gerar comportamentos estranhos. Então eu vou passar um default aqui para todo mundo, e aí a gente consegue trabalhar com esse cara. Então agora se eu rodar os nossos testes, é para dar certo. A verificação do que chegou lá no nosso repositório de search é para bater certinho com o que eu passei. Vamos ver? Bateu, beleza. Vamos rodar todo mundo de novo para ver se está tudo certinho. Vamos lá, está indo.

**[03:57]** Já estamos aí com 235 testes, bem legal. Ok, aqui já passou, já passou, e passou. Bom, todo mundo passando certinho, tudo belezinha. Então esse aí foi o último teste do nosso Mixed Genres. Se a gente for pensar no que é a responsabilidade do use case, ou do input do use case, fechamos aí os testes, a questão de listagem, ordenação, busca textual e etc. E se a gente for pensar bem, vai ser a responsabilidade lá do nosso repositório. Então é algo para a gente testar lá nos testes de integração, preferivelmente, que é os testes que a gente realmente vai ter um banco ali, mesmo que memória, e a gente consegue verificar tanto a busca textual, como também a ordenação, que é o que a gente vai fazer aí nas próximas aulas.

**[04:42]** Beleza? Então aqui a gente encerra aí os testes e implementações do nosso Mixed Genres. Tá belezinha? E é isso então. Chegamos aí, finalmente, a mais um capítulo. Beleza? Muito obrigado por estar comigo aqui e até a próxima aula. Abração, valeu!

---

← [ListGenre deve retornar uma lista vazia quando o repositório retorna vazio](../m08-use-cases-genre/f336-m08-a23-listgenre-deve-retornar-uma-lista-vazia-quando-o.md) · [Recapitulando](../m08-use-cases-genre/f336-m08-a25-recapitulando.md) →
