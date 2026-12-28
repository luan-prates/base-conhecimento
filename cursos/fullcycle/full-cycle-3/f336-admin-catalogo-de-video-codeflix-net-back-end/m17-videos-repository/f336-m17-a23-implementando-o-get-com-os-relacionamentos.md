---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 23
titulo: "Implementando o get com os relacionamentos"
duracao: "10:18"
status: transcrita
conteudo_id: 10360
video_id: "b5dcd730-006e-41a8-8ef6-39f27393250c"
temas: []
---

# Implementando o get com os relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando o Get com entidades e values objects do agregado](../m17-videos-repository/f336-m17-a22-testando-o-get-com-entidades-e-values-objects-do.md) · [Implementando o GetListByIds do GenreRepository](../m17-videos-repository/f336-m17-a24-implementando-o-getlistbyids-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar para o seguimento, o nosso teste aí. A gente fez o teste do GetNotFound, aí na última aula a gente fez ali o teste que iniciou, o teste com todas as propriedades. Inclusive aqui ficou um pequeno errinho. WithAllProper, com P maiúsculo aqui. Seguiu o nosso Pascal Key. Bom, mas enfim, agora então a gente vai fazer a questão dos relacionamentos. Deixa eu só puxar aqui. Vamos lá então. Primeiramente, a gente precisa ver que o nosso vídeo que a gente trouxe aqui, ele tem que bater os relacionamentos que a gente colocou, que vão ser os relacionamentos que estão aqui no outro vídeo, que já estão lá, por exemplo, o vídeo que a gente adicionou. Então a gente vem aqui, vai ser vídeo, ponto.

**[00:45]** Aí primeiramente a gente pode pegar o genres. Genres. Should be. E, opa, should be. Vamos ver se ele vai dar certo. Should be equivalent. Should be equivalent to. E aí a gente pega o nosso examplevideo.genres. E aí, mesma coisa, vamos ver se ele já vai conseguir achar. Mesma coisa ali para o nosso CachedMembers, e mesma coisa também para o nosso vídeos CachedMembers e Categories. Então vamos ver. Vídeo.Categories. Categories. E a mesma coisa. Should be equivalent to examplevideos.categories.

**[01:34]** Exemplevideos.categories. Mesma coisa para o CachedMembers. Vamos lá. Should be equivalent to exampleCachedMembers. CachedMembers. Should be equivalent to exampleCachedMembers. Belezinha? Então, ok. Genres, Categories, CachedMembers. Tudo aí. E agora a gente segue para o código. Mas primeiro vamos ver aqui se vai rodar. Acredito eu que esse aqui em tese não é para rodar. Se tiver tudo certo, pelo menos não é para ele rodar. Vai ficar vermelhinho porque Nenhuma que vai bater porque a gente não está preenchendo nenhum deles. Vamos ver.

**[02:20]** GetWithAllProperties. Rodou. Vamos entender o que rolou aqui. Vou colocar aqui. Porque esses genres aqui. Ah tá. É verdade. A gente não chegou a adicionar. Eita. Então seria legal a gente adicionar sim aqui. A gente vai acabar adicionando. Vai ficar 0 e 0 porque a gente tem esse número ali. Então vamos adicionar esse cara. A gente vai vir aqui. No Genres. A ForEach. Esse ForEach aqui. A gente vai fazer o seguinte. Além de eu cadastrar no banco. Deixa eu saber qual que é o que eu tenho que fechar. Esse aqui. Beleza.

**[03:05]** Então, ok. Além de eu cadastrar no banco. Eu vou adicionar esse cara ao meu Example. ExampleVideo.addCastMember. Eu vou adicionar esse cara só para lá embaixo eu conseguir já verificar aquele jeito. Então aqui é o CastMember.id. Beleza. No de baixo a mesma coisa. Vou vir aqui. Vou ver se ele já consegue colocar o block. UseBlock. Ok. Então, ok. Aqui ficou meio esquisito. A gente passa aqui para cima. E aí a mesma coisa. A gente vai adicionar o Category. Então. Na verdade é ExampleVideo.addCategory. Beleza. Ficou espertinho aqui. Adicionou.

**[03:50]** A mesma coisa com esse cara aqui também. A gente coloca o block. UseBlock. Beleza. E aí aqui a gente adiciona o ExampleVideo.addGenreGenre.id. Beleza. Ficou meio espertinho também. Já adicionou para a gente o Genre.id. Então bom. Agora já está adicionando. Então agora é para ele realmente dar o erro. Adicionei só para ficar fácil ali de fazer o teste ao final. Vamos ver. Belezinha. Agora quebrou. Poxa. Genre era esperado que tivesse uma coleção com dois itens. Mas foi encontrado uma coleção vazia. Então vamos confirmar o porquê. Que na verdade a gente nem cadastrou. Se a gente vier aqui no vídeo.

**[04:35]** E vier aqui. A gente estava no Get. Mas não está trazendo as outras questões. Os relacionamentos. Então a gente vai lá no nosso. Era no CastMember. Se eu não me engano. Vamos no nosso repositório do CastMember. E ver como que a gente fez. E a gente vai fazer bem parecido. Aqui no Get. O que a gente fazia? Na verdade aqui a gente só pegou. Eu acho que na verdade é no Category. Vamos ver o Category. Relacionamento. Get. Context Categories. Beleza. E o Genre.

**[05:25]** Genre. Genre Categories. Ele tem sim. Cadê? A gente não trouxe. A gente trouxe sim. Eu acabei pegando. Passando o batido aqui. Aqui o Get. O que a gente fez? A gente pegou ali o Genre. Beleza. E depois a gente trouxe os relacionamentos. Category IDs. A gente foi lá e trouxe os relacionamentos. E aí para cada Category ID que ele trouxe. A gente adicionou antes de retornar. E é exatamente isso que a gente vai fazer novamente. Aqui no nosso. Nosso vídeo repositório. Então vem aqui no vídeo repositório. Veio o Get. Fui lá. Peguei. Aí vi que esse cara. Ele. Não era NULL. Então é para retornar de fato. E aí eu vou ver aqui. Categories IDs vai ser igual a. Vídeo Categories. Aí é para a gente até ter esse cara.

**[06:10]** Vídeo Categories. Aonde. O Vídeo ID. Vídeo ID. É igual ao nosso Vídeo.ID. Vídeo.ID. Aí eu dou um Select. Pego ali os IDs de categorias. Dou um Trulist Async. E aí eu pego. Nosso cara. Nosso Category ID. Faço um For Each nele. E vou adicionando. Aqui é um vídeo que a gente encontrou. Vídeo.Edge Category. E aí ele vai adicionando. Como ali eu já. Chequei se era NULL ou não. Então não precisa mais desse cara. E aí a gente vai fazer a mesma coisa. Na verdade esse cara aqui. Ele não precisava também. Porque eu acabei de checar ele em cima. Mas. Checa novamente então. Então belezinha. Aqui é. A nossa Category ID. Aqui a gente vai ter o nosso. Generous IDs.

**[06:59]** Ok. E aí aqui em vez do Category. A gente pega nos Generous. Vídeo Generous na verdade né. VAR. Vídeo ID. Bate com o Vídeo ID. Select né. E aí a gente adiciona somente. Vídeo ID. Perdão né. Na verdade é Generous ID. Generous. Opa. Generous ID. Aí pega o Generous ID. Dou um Trulist Async. E. Adiciona as categorias. Na verdade agora. Generous. Então vamos ver aqui novamente. Generous. Opa. Generous IDs. Faço o For ID. E vou adicionando cada Generous. Add. Generous. Belezinha. Por fim né. A gente tem o nosso último relacionamento. Que é com o Cast Members.

**[07:45]** A gente fará a mesma coisa. Só verificar aqui. Category. Foi só lá né. Beleza. E agora a gente tem o nosso Cast Members. Então vamos lá. Vai ser Cast Members IDs. Opa. Vai mudar o de cima. Aqui não mudou o de cima né. Mas vamos por Cast Members IDs aqui. Cast. Members. IDs. Boa. Mas também não mudou o de baixo. Porque a gente vai acabar tendo que mudar manualmente. Cast Members IDs. Beleza. Cast Members IDs vai ser igual a. Vídeo Cast Members. Where. Vídeo ID bate com Vídeo ID. E aí a gente seleciona o Cast Member ID. Da nossa tabela pivô. Cast Member ID. Ok.

**[08:30]** Aí eu vou no TreeChasing. Passo ali com a Selection Token. Vem aqui. Cast Member IDs. Para cada um eu vou lá e dou. Add. Cast Member. Add Cast Member. Então ao fim o cara que eu vou retornar aqui. Ele já vai estar com esses carinhas todos aí. Eu já não preciso mais fazer isso. Vamos confirmar se é isso mesmo. Se agora vai dar certinho. Viu aqui. Ok. E roda esse cara. Opa. Belezinha. Certinho né. Aí só para a gente confirmar. A gente vê aqui. Cast Members IDs. Na verdade né. Vídeo. Add. Cast Member. Só para a gente garantir que. E aí eu venho aqui e adiciono o Cast Member.

**[09:18]** Tem que ser um Guide. New Guide né. Adiciono um Cast Member qualquer. E vem. Opa. E venho aqui. E rodo esse cara. Agora veio dar ruim. Deu ruim né. Porque eu esperava o Cast Member. Tivesse quatro IDs né. Mas. Ele acaba tendo. Dois. Três. Quatro. Cinco. Cinco itens né. Veio uma a mais. E aí ele já testou os itens também. Então bom. Só para confirmar que o nosso teste aí. Ele está realmente pegando bonitinho né. Não está passando qualquer coisa. E enfim. Agora o nosso teste aqui. Do Gatsch. Também. É para estar passando né. O Gatsch ali. Pegando com. Relacionamentos.

**[10:04]** Pegando também com. Web Robots. Pegando com categorias. E tudo bonitinho. Tudo passando certinho. Beleza. Bom. Então era isso. A gente encerra aí o Gatsch também. O Gatsch para as questões das listagens aí. Beleza. Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração.

---

← [Testando o Get com entidades e values objects do agregado](../m17-videos-repository/f336-m17-a22-testando-o-get-com-entidades-e-values-objects-do.md) · [Implementando o GetListByIds do GenreRepository](../m17-videos-repository/f336-m17-a24-implementando-o-getlistbyids-do-genrerepository.md) →
