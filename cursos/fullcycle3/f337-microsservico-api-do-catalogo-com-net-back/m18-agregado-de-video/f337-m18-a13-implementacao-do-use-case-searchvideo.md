---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 13
titulo: "Implementação do use case SearchVideo"
duracao: "05:02"
status: transcrita
conteudo_id: 12730
video_id: "16c2b277-6f57-4aac-9f42-bbb752feb4bc"
temas: []
---

# Implementação do use case SearchVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Testes unitários do use case SearchVideo](../m18-agregado-de-video/f337-m18-a12-testes-unitarios-do-use-case-searchvideo.md) · [Introdução ao módulo e criação do índice de Video](../m19-gateway-de-video/f337-m19-a01-introducao-ao-modulo-e-criacao-do-indice-de-video.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Nesta aula nós implementaremos o use case search video, já que na aula anterior nós fizemos os nossos testes unitários, nós já sabemos como esse use case deve se comportar. Vamos lá, vamos adicionar aqui um novo diretório na pasta video, lá no projeto de aplicação, nós teremos aqui o diretório search video. Beleza? Aqui dentro nós vamos ter três classes, primeiro nós teremos o nosso input, que será o search video input, nós teremos também a interface do nosso use case, que será iSearchVideo, e nós teremos aqui a nossa implementação, que é o search video. Vamos primeiro aqui no nosso input, onde nós sabemos que nós teremos aqui um iRequest, e esse iRequest aqui, ele vai se tornar um search list output de video model output, que na verdade é o retorno do nosso use case, por isso nós precisamos definir dessa forma.

**[00:58]** Além disso, nós precisamos aqui das informações de paginação, ordenação e de busca, e para isso nós vamos utilizar aqui o nosso search list input, que é uma classe base, uma classe abstrata que nós criamos justamente com esse propósito, com o propósito de nos ajudar com esses inputs. Beleza? Nós vamos implementar aqui o construtor, precisamos de ter esse construtor, mas nós vamos substituir essa implementação desse construtor por uma implementação aqui, por exemplo, de gênero. Vamos dar uma olhada aqui em searchGeneric, onde nós temos os parâmetros, os argumentos opcionais aqui, nós passamos valores de full para esses argumentos, então nós vamos fazer a mesma coisa, para nós mantermos o mesmo padrão, e para o caso de nós não termos essa informação, nós já temos aqui argumentos opcionais, beleza? Temos então o nosso search video input.

**[01:48]** Agora nós teremos o nosso iSearchVideo, que é o seguinte, é um iRequestHandler, onde nós recebemos o searchVideoInput, que nós acabamos de criar, e nós retornamos aqui esse carinha, o searchListOutput de videoModelOutput, beleza? Vamos importar os usings, perfeito, temos a nossa interface, e agora chegou a parte da implementação, searchVideo, vamos implementar aqui, nós sabemos que nós precisamos de um repositório, então vamos colocar aqui o readOnly, iVideoRepository, vamos chamar de VideoRepository, e vamos receber aqui essa instância no construtor, tá? Vamos implementar agora o método handle, primeiro nós teremos o seguinte, nós teremos um searchInput aqui, que vai vir do nosso request, e nós vamos transformar utilizando esse tool searchInput, que é o método definido lá naquela classe abstrata que nós criamos, a classe searchListInput, tá? Que já faz esse servicinho aqui pra nós, então nós já temos o nosso searchInput, e agora nós vamos receber a nossa lista de vídeos, a partir de uma chamada a nosso repositório, videoRepository, searchAssim, passando o nosso searchInput e o cancelationToken, o que nos resta então, é nós fazermos a projeção dessa lista de vídeos para o nosso output, primeiro eu vou deixar esse método aqui como sendo um método assíncrono, e agora eu farei a projeção, e nós já vamos retornar também, então nós teremos aqui o meu searchListOutput, beleza, onde nós teremos aqui vídeos.currentPage, que é o primeiro argumento, depois nós teremos aqui o perPage, então vídeos perPage, depois nós teremos aqui o total, então

**[03:30]** vídeos total, e agora sim nós temos a nossa lista readOnly de vídeos, então nós teremos vídeos.items, select pra projetar, e nós vamos chamar vídeoModelOutput, que é a nossa classe, e vamos aqui utilizar o fromVideo, tá, e nós por fim teremos um toList, e dessa forma nós temos aqui já o nosso método handle implementado, para verificar se ele está funcionando, nós precisamos executar os nossos testes, então vamos voltar aqui para os nossos testes unitários, beleza, unitTests, application, temos aqui vídeo, e agora nós vamos primeiro ajustar os imports, então vamos até a nossa feature, vamos aqui importar os usings, beleza, tudo importado, agora vamos até a nossa classe de testes, nós precisamos do FluidAssertions aqui, eu acho que é só isso, já não temos mais nenhum outro erro, vamos executar os nossos testes para verificar se eles estão funcionando, na verdade temos um único cenário, e beleza, o nosso returnSearchResult está funcionando com sucesso, então nós já temos aqui o nosso useCase concluído, na verdade todos os nossos useCases já estão concluídos, se mais pra frente aí nós decidirmos que seja melhor nós criarmos algum outro useCase para um caso específico, ou alguma necessidade nova lá do nosso front-end, nós criaremos outro, mas o que havia sido planejado é isso, tá, eu espero que você tenha gostado, e nós nos vemos no nosso próximo módulo.

---

← [Testes unitários do use case SearchVideo](../m18-agregado-de-video/f337-m18-a12-testes-unitarios-do-use-case-searchvideo.md) · [Introdução ao módulo e criação do índice de Video](../m19-gateway-de-video/f337-m19-a01-introducao-ao-modulo-e-criacao-do-indice-de-video.md) →
