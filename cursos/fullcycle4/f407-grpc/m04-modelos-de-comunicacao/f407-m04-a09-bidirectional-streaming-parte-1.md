---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Modelos de comunicação"
aula: 9
titulo: "Bidirectional Streaming - Parte 1"
duracao: "03:59"
status: transcrita
conteudo_id: 15713
video_id: "10042908-2d9f-45c8-b425-db0400947ee2"
temas: []
---

# Bidirectional Streaming - Parte 1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Modelos de comunicação](f407-m04-modelos-de-comunicacao.md)

← [Client Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a08-client-streaming-parte-2.md) · [Bidirectional Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a10-bidirectional-streaming-parte-2.md) →

## Transcrição

**[00:00]** Bom pessoal, o último modelo de comunicação que o gRPC oferece é o streaming bidirecional, que como o próprio nome sugere, é uma junção entre o server streaming e o client streaming. E para nós exemplificarmos, nós criaremos um outro método que será uma variação desse primeiro método. Então nós tínhamos aqui esse getStockPrice, que recebe o código de uma ação e retorna o preço para aquela ação. Agora nós teremos o GetStockPriceBidirectionalStream que vai receber aqui um stream de StockRequest, ou seja, nós podemos enviar vários códigos de ações através do tempo e nós esperamos receber de volta o preço de cada uma dessas ações através de um stream. E nós iremos criar aqui um modelo de comunicação do tipo de ping pong, onde o cliente envia uma mensagem e o server já processa essa mensagem e retorna a resposta para essa mensagem.

**[00:54]** Bom, nós iremos utilizar os conceitos que nós utilizamos para os outros dois modelos de comunicação, portanto, eu sugiro que você pause essa aula e tente criar a implementação para esse método por conta própria, porque realmente não vai ter nada de novo, certo? Então, tente fazer aí, depois você volte para entender como eu fiz. Vamos lá então. Salvei aqui o arquivo .proto, agora eu vou fazer o build do nosso projeto, build solution. Beleza, vamos aqui até o nosso service e vamos criar um override deste método. Então public override, override. Nós já temos aqui o método getStockPriceBidDirectionalStreaming, onde nós iremos agora receber dois streams, um para leitura e um para escrita.

**[01:41]** Nós temos o requestStream e o responseStream. Então nós faremos o seguinte, nós vamos seguir a mesma lógica que desse request stream move next para nós lermos o nosso stream beleza nós estamos passando aqui o cancellation token para que quando o cliente solicite o cancelamento caso ele ele solicite, então a gente pare de ler aqui esse stream ou quando nós tivermos também o deadline caso haja deadline para esse request. Nós vamos colocar aqui um assim e agora nós iremos então escrever no nosso responseStream. responseStream.writeAsync nós vamos chamar aqui o método getStockPrice passando a mensagem atual, passando aqui o mesmo contexto, e não podemos nos esquecer de colocar um await.

**[02:32]** E era isso. Então, o método mais simples que nós criamos até agora é esse daqui onde nós juntamos client e server streaming. E é isso. Então, nós vamos testar agora para verificar se está funcionando. Deixa eu executar aqui a aplicação. Deixa eu navegar aqui até o post, mas na verdade eu já estava testando, né? Eu criei uma implementação para teste, então você pode observar aqui que eu tenho já esse GetStockPriceBidirectionalStream. Mas só para garantir, vamos fazer um reload aqui do nosso arquivo .proto. Vamos manter selecionado aqui o mesmo método, vamos voltar para message, eu vou limpar as mensagens que eu tenho aqui no console e agora eu vou enviar aqui Petri3 então vamos dar um invoke, vamos enviar a primeira mensagem, send e beleza, nós temos aqui o price do Petri3 recebido, podemos enviar agora Petri4, vamos enviar e temos o price para o Petri4 também recebido, podemos enviar agora Petri 4, vamos enviar e temos o price para o Petri 4 também recebido e podemos enviar aqui quantas ações nós quisermos, realmente não há o limite de quantas mensagens nós podemos enviar podemos testar e ao finalizar nós damos um end streaming aqui e a nossa chamada é finalizada, podemos observar pelos logs que de fato a consulta está sendo realizada com sucesso.

**[03:48]** Então é isso. Nós temos aqui um stream para leitura e um stream para resposta. E agora nós iremos trabalhar no client, porém isso na nossa próxima aula. Vejo você lá.

---

← [Client Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a08-client-streaming-parte-2.md) · [Bidirectional Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a10-bidirectional-streaming-parte-2.md) →
