---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 1
titulo: "Sobre os desafios da parte de Video"
duracao: "03:31"
status: transcrita
conteudo_id: 11962
video_id: "959a2b1b-b2a3-44f0-bef4-7b67939014d4"
temas: []
---

# Sobre os desafios da parte de Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Testes end to end de genre](../m18-genre-api/f344-m18-a07-testes-end-to-end-de-genre.md) · [Criando entidade Video](../m19-video-entidade/f344-m19-a02-criando-entidade-video.md) →

## Transcrição

**[00:00]** Salve, beleza? Continua a nossa saga aqui no nosso Codefix, o nosso admin do catálogo. Chegou a hora, pessoal. Nós vamos lidar com o agregado, que é o mais desafiador, dado o contexto que ele se encontra, porque o agregado de vídeo é o principal agregado do nosso projeto, porque sem vídeo ali, o usuário, o cliente, vamos lembrar da linguagem ubíqua, não vamos falar usuário, o nosso consumidor, o cliente, não vai conseguir ver o conteúdo. O nosso objetivo é disponibilizar conteúdo para as pessoas. E isso é bem lógico, porque a gente vai acabar vendo que concentra-se muito mais informações nesse agregado do que em outros.

**[00:47]** A gente tem até o momento cast member, gênero, categoria. A gente vai ver aqui em vídeo, nós vamos precisar de título, ano de lançamento, se ele é algo que vai aparecer na página principal ou não, se ele é estreia. Acho que assim que fala, estreia, mas aí ele vai ter relacionado com categoria, com gênero. Então, ele concentra um monte de informações fora a questão do payload. Então, nessa aula, eu queria só refrescar a memória de vocês em relação aos nossos desafios que a gente tem daqui para frente, não necessariamente nesse capítulo. Mas nós estamos aqui com a nossa aplicação que gerencia os vídeos, gêneros, categorias e membros de elenco.

**[01:32]** Tudo está sendo mandado aqui para o MySQL. Mas agora, com o vídeo, nós vamos ter alguns uploads que vão ser feitos, não vão ser somente um, vão ser vários uploads. Eu vou ter o arquivo do vídeo, tem o trailer, tem mais três thumbnails que nós vamos lidar. Então, tem tanto imagem quanto vídeo. Isso tudo é publicado num bucket externo. A gente vai usar o Google Cloud Storage como bucket e aí vem desafios de como testar, de como gerenciar isso na aplicação. E quando se faz uma nova publicação ali, vai ser feita, ou melhor, quando se faz um novo payload, nós vamos publicar o evento, esse acontecimento, no ReptMQ, para que o microserviço de encoder de vídeo faça a conversão ali e deixe no formato MPEG-10, porque a gente sempre vai subir com o MP4.

**[02:35]** Então, vai ser interessante porque agora nós temos vários detalhes que vão ter que ser consolidados ali com o DDD, com a Texture, como que eu mexo com o payload, como que eu faço a modelagem do agregado que vai satisfazer essas necessidades todas aí do vídeo. Então, esse é o nosso desafio, pessoal. Nós já sabemos muitas coisas. Se você chegou até o momento aqui desse capítulo, você já sabe muita coisa de Domain Domain Design, muita coisa de DDD, muitas coisas do Nesting, como fazer a organização. Então, é legal agora que a gente vai se concentrar somente em coisas novas, somente nesses desafios.

**[03:20]** É muito mais fácil de eu passar isso agora para vocês. Então, preparados para mais uma mini saga aqui? Então, vamos continuando a nossa saga. É isso aí e até a próxima.

---

← [Testes end to end de genre](../m18-genre-api/f344-m18-a07-testes-end-to-end-de-genre.md) · [Criando entidade Video](../m19-video-entidade/f344-m19-a02-criando-entidade-video.md) →
