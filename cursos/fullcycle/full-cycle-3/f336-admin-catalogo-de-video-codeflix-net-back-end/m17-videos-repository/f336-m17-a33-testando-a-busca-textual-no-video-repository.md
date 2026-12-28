---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 33
titulo: "Testando a busca textual no Video Repository"
duracao: "07:35"
status: transcrita
conteudo_id: 10396
video_id: "419bc669-742d-454b-9974-449d6f7b5346"
temas: []
---

# Testando a busca textual no Video Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando a paginação da busca no Video Repository](../m17-videos-repository/f336-m17-a32-implementando-a-paginacao-da-busca-no-video.md) · [Implementando a busca textual do VideoRepository](../m17-videos-repository/f336-m17-a34-implementando-a-busca-textual-do-videorepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui, então, a gente vai para a nossa próxima alteração na busca, a nossa próxima feature de busca do nosso vídeo, do vídeo repositor, que vai ser a questão de buscar por nome. Lembrando que aqui a busca vai ser simples, porque a gente está falando do microserviço de gestão de vídeo. Não é o microserviço que o usuário vai buscar o vídeo, por enquanto. É o microserviço que o administrador, que o staff que cadastra os vídeos vai buscar. Então, ele consegue buscar pelo título, ele não precisa buscar pela descrição. Já lá no microserviço do search que os usuários vão usar, a gente vai fazer um search muito mais elaborado, um elastic search, onde o usuário procura descrição, categoria, enfim, a busca se dá por completo.

**[00:49]** Por isso que aqui a gente vai trabalhar somente com o search do título, por enquanto, não o search do título do vídeo. Belezinha? E, bom, vamos lá escrever o nosso teste, então. Vamos lá, aqui nos testes, né? Espera aqui. O nosso, opa, na verdade o vídeo a gente já foi na integration, edgeframe. Vídeo, vídeo repositor, e bora lá. Bom, deixa eu só ver se tem alguma coisa aqui que a gente vai colocar certinho, não precisa tirar nenhum using. Aqui é a última vez que a gente fez o theory, né? A gente vem aqui, arranca esse cara aqui. Arranca não, né? Na verdade duplica. E vamos pegar uma base ali do que a gente fez para o category, por exemplo. Vamos lá.

**[01:35]** E aí a gente vem aqui no teste do category. E aqui a gente vai ter o search order, search by text. Exatamente esse cara aqui. E aí lá no category a gente acabou criando a busca e passando aqui alguns parâmetros que a gente conseguia filtrar e ver se estavam batendo. Acho que aqui a gente vai até fazer bem parecido. Vou pegar aqui. Podem até ser esses mesmos nomes aqui. E aí, lembrando, a gente acabou criando lá na nossa fixture um getExampleCategoriesListWithNames. E aí a gente acabava criando aqui novas categorias com os nomes, com alguns nomes específicos.

**[02:21]** Então a gente vai fazer algo bem parecido. Vamos lá no nosso video repository test. Eu criei esse cara aqui novamente. Vamos mudar aqui. Search, então. Search by text. Na verdade, search by title. Search by title. Fica até mais expressivo um pouquinho. Search by title. Aí a gente coloca aqui aqueles dedos. A gente pode aproveitar eles igual. Aqui também vai mudar bastante. A gente vai colocar aqueles parâmetros novos. Belezinha. Ok, search by title. Então, search. Está tudo aqui. GetExampleVideosList.

**[03:06]** Aí a gente gerava uma quantidade. Agora, na verdade, a gente vai gerar por uma lista de nomes que a gente vai estar passando. Eu vou vir aqui, então. Fazer o seguinte. GetExampleVideosList. E aqui. GetExampleVideosListByNames. ByNames. Beleza. E aqui, na verdade, eu vou pegar uma lista de strings. List. E vai ser de uma lista de strings. De Names. Belezinha. Aqui, em vez de gerar, eu vou pegar o Names e fazer um select nele. Names. Aí eu dou um select nele. Vem aqui.

**[03:52]** Names. E esse GetExampleVideos aqui, na verdade, eu vou fazer com que ele receba um title aqui. Na verdade, ByTitles. ByNames ficou meio... ByTitles. Aí aqui vai ser Titles. Titles. E aí, belezinha. Show. Aqui no GetVariableTitle, então, a gente vai fazer o seguinte. Aqui eu vou receber uma string. Title. Que ela pode ser... Que ela é nua do bom, né? E, por default, vai ser nua. Então, aqui, eu vou fazer pegar o title ou pegar um GetVariableTitle. Então, beleza. Se o title vier, pega ele. Se não vier, pega o GetVariableTitle.

**[04:37]** E aí, aqui, a gente passa o title. Na verdade. Title. E aí, aqui, a gente passa o title também. Title. Ok? Na verdade, passando assim, porque depois, se a gente criar mais parâmetros, a gente consegue trabalhar com um posicional tranquilo ali, né? Não precisa seguir uma posição. A gente pode alterar eles tranquilinho. Então, aqui, a gente já vai criar uma lista, né? Baseada nos títulos que a gente passar. Vamos lá no Category novamente, só pra gente pegar aqui essa lista. Tchã, tchã, tchã. Beleza. Então, ok. Vamos voltar no nosso Depositor Artístico. Agora, então, fixture. A gente tem aqui, opa.

**[05:24]** Ah, ok. GetExamplesVideoListByTitles. ByTitles. E aqui, a gente manda um new com esses caras. Tchã, tchã, tchã. E boa. A gente pode fazer isso aqui, né? Pra simplificar um pouquinho. Isso aqui também. Bom. Acho que isso aí, então, né? A gente vai pegar a lista com esses caras aqui. E aí, a gente recebe aqui um search. Então, agora a gente vai vir aqui no nosso input. E agora, de fato, teremos um search, né? Aqui antes a gente não tinha no search. Agora teremos. Search. Beleza. Aqui, Default.

**[06:12]** Ok. Default até aqui. Tudo certo. Agora temos o search. Também a gente precisa passar a página per page. Então, esse eu já tô passando. Tá ok. O Expected 20 Items Returned. Eu vou vir aqui. E setar, né? O Items aqui eu espero que venha aquela quantidade de itens. Expected 20 Items Returned. E aqui no meu total também não vai ser mais toda a lista, né? Porque vai ser o total somente após a filtragem. Então, eu tenho aqui o meu Expected 20 Total Items. Ok? Que também é quebradinho ali o total que eu espero receber. Bom. Opa. Vamos ver, então. Vamos rodar esse cara e ver o que vai acontecer. Se ele vai conseguir achar, se não vai. Vamos lá. Na verdade, ele não vai, né?

**[07:05]** A gente já sabe que não vai porque a gente ainda nem implementou. Então, ok. Aqui, né? A gente esperava que viesse por total de um resultado, mas veio nove. Todos aqui você vai ver que veio nove, né? Por quê? Porque não tá rolando filtragem. Tá vindo tudo. Ok? Então, bom. Nessa aula que a gente fez o teste, na próxima aula a gente parte pra, de fato, escrever ali a consulta. A consulta filtrando pelo Tyson, beleza? Igual a gente fez nos outros. A gente faz, passa o teste e vai pro próximo. Beleza? Bom. Obrigadão por estar comigo mais uma aula e até a próxima. Valeu. Abraço.

---

← [Implementando a paginação da busca no Video Repository](../m17-videos-repository/f336-m17-a32-implementando-a-paginacao-da-busca-no-video.md) · [Implementando a busca textual do VideoRepository](../m17-videos-repository/f336-m17-a34-implementando-a-busca-textual-do-videorepository.md) →
