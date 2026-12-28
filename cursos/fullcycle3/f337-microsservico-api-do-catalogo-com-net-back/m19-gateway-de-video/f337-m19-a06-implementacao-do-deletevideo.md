---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Vídeo"
aula: 6
titulo: "Implementação do DeleteVideo"
duracao: "02:24"
status: transcrita
conteudo_id: 12736
video_id: "6d21b520-336d-419c-93fb-49ea9b696763"
temas: []
---

# Implementação do DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Vídeo](f337-m19-gateway-de-video.md)

← [Testes de Integração do DeleteVideo](../m19-gateway-de-video/f337-m19-a05-testes-de-integracao-do-deletevideo.md) · [Testes de integração do SearchVideo](../m19-gateway-de-video/f337-m19-a07-testes-de-integracao-do-searchvideo.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós iremos implementar o método deleteAsync lá do repositório de vídeos. Então, vamos abrir aqui o projeto de infraestrutura, nós iremos acessar a pasta repositories e iremos acessar o arquivo vídeo repository. E aqui dentro nós temos um método deleteAsync. Então, nós vamos utilizar o client do Elasticsearch para nós acessarmos a operação deleteAsync. E aqui nós vamos passar o tipo do nosso módulo, que vai ser o videoModel, para que o Elasticsearch saiba qual o índice que ele deve utilizar como referência, uma vez que nós mapeamos esse módulo para o índice de vídeos. Aqui nós vamos passar o id do vídeo, nós temos o id como parâmetro, e claro, vamos aqui reencaminhar o cancellationToken. E beleza, essa é a operação que nós precisamos para excluir um vídeo. A questão é a seguinte, quando um documento não existe, nós não temos uma exceção sendo lançada. Para isso, nós precisamos capturar o retorno desse deleteAsync e verificar se o documento foi encontrado ou não.

**[01:01]** Então, faremos isso da seguinte forma, nós declararemos aqui uma variável, nós chamaremos de response, nós vamos obter aqui o resultado dessa operação, e nós teremos uma condição, que será a seguinte, se response.results por igual a resultsNotFound, documento não encontrado, nós lançamos uma exceção. Será uma exceção do tipo NotFoundException, e nós teremos aqui, vídeo com esse id específico, NotFound. Beleza, salvamos qualquer outra exceção, somente relembrando, eu já expliquei isso algumas vezes, mas algum outro tipo de exceção, como erro de comunicação, alguma coisa do tipo, um índice que não foi criado, seja lá o que for, será lançada já automaticamente. Mas para esse caso aqui específico, nós temos que verificar essa condição, beleza? Então, nós temos aqui a nossa implementação, nós vamos navegar até os testes que nós criamos, os testes de integração, vamos até vídeo, delete vídeo, vamos abrir aqui essa classe, e nós vamos agora executar todos esses testes, vamos verificar se tudo está funcionando corretamente. Beleza, os testes estão sendo executados, e aqui está, temos os dois cenários que nós criamos, sendo executados com sucesso. Espero que você tenha gostado dessa aula, e nós nos vemos na nossa próxima aula.

---

← [Testes de Integração do DeleteVideo](../m19-gateway-de-video/f337-m19-a05-testes-de-integracao-do-deletevideo.md) · [Testes de integração do SearchVideo](../m19-gateway-de-video/f337-m19-a07-testes-de-integracao-do-searchvideo.md) →
