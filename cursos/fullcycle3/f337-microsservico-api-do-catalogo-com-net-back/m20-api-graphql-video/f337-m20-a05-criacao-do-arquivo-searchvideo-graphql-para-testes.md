---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 5
titulo: "Criação do arquivo SearchVideo.graphql para testes"
duracao: "01:30"
status: transcrita
conteudo_id: 12743
video_id: "50f5ec80-fcd0-4ca7-b8e0-1ed6568af97a"
temas: []
---

# Criação do arquivo SearchVideo.graphql para testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Criação das Test Fixtures](../m20-api-graphql-video/f337-m20-a04-criacao-das-test-fixtures.md) · [Testes e2e da query SearchVideo](../m20-api-graphql-video/f337-m20-a06-testes-e2e-da-query-searchvideo.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós continuaremos a trabalhar nos nossos testes. Essa será uma aula bem simples, será uma aula rápida. Nós iremos adicionar aqui na pasta search video, que nós criamos na aula anterior, o arquivo GraphQL com a operação que nós iremos testar, com a query que nós iremos testar. Então, vamos aqui adicionar um GraphQL file, e esse será o arquivo searchvideo.graphql, beleza? E aqui nós teremos a nossa query, assim como nós fizemos para todas as demais entidades. Então, vou copiar o conteúdo dessa query e nós vamos analisá-lo. Nós temos aqui a definição da query search video, onde nós recebemos parâmetros de paginação, busca e ordenação. Esses parâmetros, então, são utilizados aqui dentro do nosso campo vídeos.

**[00:47]** Esse campo espera alguns parâmetros, que são justamente os parâmetros que nós definimos aqui em cima. Novamente, paginação, ordenação e busca. Aqui nós obtemos todos os campos que nós estamos expondo, current page, per page, total e items. E para items, nós temos aqui todos os nossos campos, id, title, description e assim por diante. Inclusive, temos os campos também dos nossos relacionamentos, categories, genres e cast members. Beleza? Então, essa daqui é a operação que nós iremos testar. Nós precisamos ter esse arquivo dentro do nosso projeto para que o cliente identifique e disponibilize para nós essa query search video. Beleza? Espero que você tenha gostado e nós nos vemos na nossa próxima aula.

---

← [Criação das Test Fixtures](../m20-api-graphql-video/f337-m20-a04-criacao-das-test-fixtures.md) · [Testes e2e da query SearchVideo](../m20-api-graphql-video/f337-m20-a06-testes-e2e-da-query-searchvideo.md) →
