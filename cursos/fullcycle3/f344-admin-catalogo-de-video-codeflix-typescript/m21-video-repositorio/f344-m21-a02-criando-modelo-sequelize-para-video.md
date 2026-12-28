---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Repositório"
aula: 2
titulo: "Criando modelo sequelize para Video"
duracao: "06:54"
status: transcrita
conteudo_id: 12057
video_id: "73098a38-93a1-4a0e-ad86-6d74c12d625d"
temas: []
---

# Criando modelo sequelize para Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Repositório](f344-m21-video-repositorio.md)

← [Abstração do repositório de Video e in memory](../m21-video-repositorio/f344-m21-a01-abstracao-do-repositorio-de-video-e-in-memory.md) · [Modelos sequelize para os arquivos do video](../m21-video-repositorio/f344-m21-a03-modelos-sequelize-para-os-arquivos-do-video.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuamos a acessar aqui o nosso code Swift, o nosso admin do catálogo. Agora, vamos ver como modelar o agregado de vídeo com o SQLite. Chegou a hora de a gente responder uma série de dúvidas que, provavelmente, você está passando em algum projeto ou você começou a pensar ao ver aqui as aulas, porque agora a gente tem um agregado bem mais complexo que vai acabar gerando esses desafios. Então, eu já trouxe uma implementação básica do que a gente já viu aqui do curso. Então, eu acabei criando um vídeo model dentro da pasta SQLite e, baseado no que a gente viu aqui no curso, nós podemos modelar aqui um vídeo model que vai ter uma tabela chamada de vídeos que não vai ter o timestamps que a gente está fazendo o nosso controle.

**[00:54]** Então, vai ter lá o video ID, que é a primary key, que é o do tipo UUID, o title, que é 255 caracteres, o description, que é string, o ano de lançamento que é o inteiro, a duração também que é o inteiro. Já para o caso do rating, a gente pode usar um enum. Muitas vezes você está usando um URM. Alguns URMs lidam de uma forma ruim com o enum, mas aqui no caso de SQLite é bem tranquilo. Colocando isso aqui é uma segurança mais, porque se eu tentar inserir um valor fora da faixa, a gente está pegando todo o enum aqui, vai acontecer um erro, então esses campos aqui todos são obrigatórios, que é o allow no igual a falso.

**[01:42]** Aí tem with opened e with published. With published são booleanos e vem os relacionados. CategoriesId, GenresId e CastMembersId. Aquela mesma história lá dos gêneros com categoria. A gente vai criar duas variáveis, uma para poder trabalhar somente com a tabela pivot, para poder otimizar a nossa consulta e o belongsToMain que serve aqui em algum momento que a gente quiser pegar ali o relacionado hidratado, mas dificilmente vai acontecer aqui no nosso contexto, mas fica aqui ele já com a modelagem feita e created yet.

**[02:32]** E aqui para baixo nós vamos ter as tabelas pivot, então eu vou ter o CategoryVideo, aqui não tem necessariamente uma uma ordem de como que a gente vai criar o nome da tabela, estou sempre colocando, porque eu tenho dois modos, tem o Category e tem o Video, estou sempre colocando em ordem alfabética e aí eu separo eles por underscore. Então a gente tem aqui o CategoryVideo, que tem ali as duas chaves estrangeiras que vão ser chaves primárias, para o caso do GenreVideo, o Genre vem primeiro também, então coloquei o nome dessa forma, as duas chaves primárias e estrangeiras e o CastMemberVideo. Então, nada diferente do que a gente já não viu aqui no curso, apenas com mais linhas, um pouco mais complexo.

**[03:24]** Aí a questão, pessoal, vamos voltar lá para o VideoAggregate. Nós temos que contemplar aqui, nós temos que contemplar o Banner, o Thumbnail, o ThumbnailRef, o Trailer e o VideoMid. Todos eles são objetos de valores que vão ter alguns campos. No caso das imagens, se eu não me engano, são dois campos que nós estamos trabalhando, que é o Name e o Location, e no VideoMid, ali no Trailer, temos quatro campos. Se eu não estou enganado, são os quatro campos, que eu tenho o Status, os dois Locations e o Name. Aí que vem a pergunta, como que nós vamos modelar isso no banco de dados?

**[04:16]** Vai ser uma tabela? Vão ser campos? Essa dúvida é muito comum. Eu quero deixar, vou deixar inclusive para a próxima aula, essa questão, para a gente poder começar do zero, e eu já levantei essa pulguinha atrás da orelha de vocês, porque é o que eu estava falando na aula anterior, que não existe uma... você vai achar algumas recomendações no livro do Vernon, no Redbook, que ele é um complemento para o azul, porque no azul você não vai encontrar respostas quanto a isso. E, na verdade, o DbD não se atreveria a dar respostas.

**[05:06]** O DbD está preocupado com a modelagem do domínio, aquela história de atacar a complexidade no coração do software. Ele não está preocupado em como você vai armazenar os dados. Ele pode até te dar recomendações. A questão que a gente tem que ter bem claro na nossa cabeça é essa. Vai ler lá o livro do DbD, vai chegar aqui nessa situação e vai gerar dúvidas. Você vai ver que várias pessoas ao longo de palestras e fóruns e Stack Overflow vão perguntar qual é a forma correta de fazer esse armazenamento. E a resposta correta para isso é que não existe forma correta. Existe a forma que é adequada dado o contexto da sua aplicação, o tipo de banco de dados.

**[06:00]** Muitas vezes você tem que conhecer o seu banco de dados para saber qual seria a forma de armazenamento mais eficiente. Pensando que a gente trabalharia com tabelas, qual seria o impacto de separar isso aqui em tabelas na hora que eu tenho que tanto salvar e buscar. Vai ser grande? Vai ser pequeno? Então, tudo isso muda a nossa modelagem. Não existe uma resposta correta. Isso que eu já quero deixar claro. Eu vou passar uma abordagem de fazer isso na aula que vem. Não significa que ela é a correta. Mas vai ser uma abordagem para ser prática, dado o contexto que a gente tem aqui e também usando ali o próprio MySQL trazendo o mínimo de impacto.

**[06:50]** Então, vamos seguir na nossa saga? É isso aí e até a próxima.

---

← [Abstração do repositório de Video e in memory](../m21-video-repositorio/f344-m21-a01-abstracao-do-repositorio-de-video-e-in-memory.md) · [Modelos sequelize para os arquivos do video](../m21-video-repositorio/f344-m21-a03-modelos-sequelize-para-os-arquivos-do-video.md) →
