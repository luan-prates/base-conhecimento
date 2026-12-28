---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 9
titulo: "Assertions dos relacionamentos nos testes do Insert"
duracao: "08:39"
status: parcial
conteudo_id: 10298
video_id: "ec9b743d-3190-4fe1-9978-ea354b411755"
temas: []
---

# Assertions dos relacionamentos nos testes do Insert

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando os relacionamentos no VideoRepository](../m17-videos-repository/f336-m17-a08-implementando-os-relacionamentos-no.md) · [Testando os valores das imagens e dos vídeos no Insert](../m17-videos-repository/f336-m17-a10-testando-os-valores-das-imagens-e-dos-videos-no.md) →

## Transcrição

> A legenda da plataforma termina em 06:54 de 08:39. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Na tal daqui, a gente vai continuar ali na última aula. A gente revisou aqui, realmente, esse carinha a gente vai ter que refazer a maneira como a gente fez os assertions, porque a gente não vai fazer o assertion direto aqui no general, né, porque esse cara não vem, é o repositório que vai montar. E como a gente está testando o repositório, ele vai montar no get, então lá no get a gente vai testar se ele vai montar assertion, né. Mas é que a gente está gravando, então a gente vai testar, na verdade, direto nas tabelas, igual a gente fez aqui. Pega o assertion dbContext, né. É que eu peguei o vídeo, mas, na verdade, o que eu vou pegar vai ser a nossa tabela de relacionamentos. Esses carinhas aqui, até, pra mim, não precisa testar, não é algo queira testar aqui, então vamos lá.

**[00:51]** Aqui a gente pega o nosso assertion dbContext, né, ele vai ter o vídeo categories. É, a gente pode começar com os vídeos categories, né. Should have count 1? Não sei, vai depender ali dos categories que eu gerei, né, ponto count, vai depender de quantas categorias ele gerou. Só que aqui, tem uma coisinha também, que esse carinha aqui, ele está retornando em enumerable, né. Cache members, também em categorias, ali embaixo, nosso general está retornando em enumerable. E o enumerable não é tão legal, porque todas as vezes que a gente chamar, ele vai acabar executando isso aqui novamente, né. E aí, pode ser que se a gente roda em dois lugares diferentes, para comparar se você vai bater, ele vai acabar criando uma lista totalmente diferente.

**[01:39]** Então, aqui, em vez de ser o enumerable, a gente vai retornar de fatalista. E aqui, também, a gente já vai resolver com o toList, beleza. Bom, aqui, praticamente, a gente vai fazer a mesma coisa para o restante, né, getRandomCategories, a gente vai mudar para uma lista, e mesma coisa aqui, ao final, a gente manda um toList, belezinha. E, no de cima, a mesma coisa, vamos lá, getRandomCategories, e aqui, a gente retorna esse cara com o toList. Chegou! Então, agora, vamos voltar ali. Beleza, tem esse carinha aqui. Mas, vamos lá para o nosso teste.

**[02:26]** VídeoPostalTest, né. E, agora, a gente segue aqui, do mesmo jeito. Aqui, a gente vai pegar os vídeosCategories, né. Na verdade, aqui, eu fiz errado, né. Eu vou jogar esse cara com a variável, né. Vai, pb, vídeosCategories, e aí, vai ser igual, né, vídeosCategories.toList. Posso dar um toListRacing aqui, também, tranquilo, né. Mas, ok, vou recuperar esses caras em uma lista. Essa lista, aí, sim, vai ser o shouldHaveCount, né, na verdade. ShouldHaveCount, e a contagem, tem que bater com a contagem do outro carinha que a gente criou, né. ShouldHaveCount, categoriesCount. Depois, a gente faz a contagem.

**[03:11]** Vamos ver aqui se o compiler te acertou. For each, né, aí, eu pego cada vídeoCategory. Então, eu vou chamar de relation, cada relacionamento. Relation. Cada relacionamento, ali, e vou pegar o id, shouldBeOneOf. É, shouldBeOneOf, até daria certo aqui, né. Mas, vamos fazer o seguinte, na verdade. Aqui, a gente vai transformar esse cara num array de ids, pra gente fazer com shouldBeEquivalente, né. A gente vai criar dois arrays de ids e ver se eles são equivalentes. Então, aqui, eu peguei a lista, né. Todos os relacionamentos que a gente tem lá no banco. Todos os relacionamentos que a gente tem lá.

**[03:58]** Na verdade, aqui, eu posso, só pra garantir, né, que não vai dar erro no teste. Vamos fazer o seguinte. Where, e aqui, a variante relation. E, relation.videoId. VideoId, tem que bater, né. O nosso vídeo é example. ExampleVideo. ExampleVideo.id. Beleza. Todos os ids tem que bater com esse cara. E, ao final, a gente o deixa aqui pra consolidar ele numa lista. Belezinha. Então, agora, de posse aqui dos vídeos. Os vídeos sendo os relacionamentos desse vídeo, né. Os relacionamentos entre vídeo e categoria desse vídeo em específico. Aí, a gente verifica se o número tá batendo. E, logo após a gente verificar o número.

**[04:44]** Porque a gente verificou o número só pra ficar melhor aqui. Porque se o número não bater, ele tá só ferrado. E a gente já vem aqui e verifica, né. Aí, depois, a gente configura, faz o shouldBeEquivalente. Mas, pra fazer o equivalente, a gente dá um select aqui. Então, relation. E, aí, eu pego o relation só dos ids das categorias. Relation.CategoryId. CategoriaId. Beleza. .toList. E, aí, o que eu quero fazer aqui é ver se esse toList. Ele tem que ser equivalente a isso. shouldBeEquivalenteTo. E, aí, equivalente a o quê? Faço a mesma coisa. Vou lá nos meus categories. Dou um select e pego somente o id. Ou seja, as minhas categorias, né. Eu peguei todas as categorias. Verifiquei a quantidade. Aí, eu venho aqui e dou um select para trazer somente os ids.

**[05:32]** E verifiquei se essa lista de ids é o equivalente à lista de ids das minhas categorias que está aqui em cima. Foi o que eu criei, né, para inserir. Então, tem que bater exatamente naquele cara. Com um category aqui. Beleza. Então, é pra ver se realmente bateu. Se gravou certinho. Então, vamos voltar aqui no nosso teste. E, na verdade, ele não estava passando. Ele passou aqui porque eu estava fazendo um teste. Na última aula, ele não estava passando. Aqui está verdinho porque eu acabei fazendo um teste antes de gravar a aula. Mas, vamos lá. Passou e passou. Então, categorias, né. Ele chegou aqui, verificou as categorias. As categorias estão batendo e passou bonitinho. Vamos fazer, então, agora para o nosso geomers, né. Então, var dbgeomers.

**[06:20]** Vamos ver se coparam. Na verdade, db. Db. Vídeo. Vídeos. Categorias. O relacionamento. Assert the context. Vídeo geomers. Relation. Beleza. E, agora, a gente vai fazer igual de baixo. Primeiro, a gente verifica igual de cima. O headcount. Beleza, o headcount bateu. Db.

---

← [Implementando os relacionamentos no VideoRepository](../m17-videos-repository/f336-m17-a08-implementando-os-relacionamentos-no.md) · [Testando os valores das imagens e dos vídeos no Insert](../m17-videos-repository/f336-m17-a10-testando-os-valores-das-imagens-e-dos-videos-no.md) →
