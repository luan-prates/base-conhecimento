---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Modelos de comunicação"
aula: 4
titulo: "Server Streaming - Parte 1"
duracao: "07:12"
status: transcrita
conteudo_id: 15708
video_id: "5d242711-a437-4884-82e9-52bd3c0a8cd9"
temas: []
---

# Server Streaming - Parte 1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Modelos de comunicação](f407-m04-modelos-de-comunicacao.md)

← [Implementando o client em Node](../m04-modelos-de-comunicacao/f407-m04-a03-implementando-o-client-em-node.md) · [Deadline](../m04-modelos-de-comunicacao/f407-m04-a05-deadline.md) →

## Transcrição

**[00:00]** Imagine agora que a gente queira saber o preço de uma ação através do tempo, quase que em tempo real. Bom, a primeira coisa que nós poderíamos pensar, tendo já trabalhado com APIs REST, é escrever um client, onde nós teríamos ali um loop, e nós iríamos enviar várias vezes, várias requisições ao nosso server através do tempo. Poderíamos definir o intervalo de 5 segundos, por exemplo, a cada requisição, e nós teríamos ali o preço da ação a cada 5 segundos. Essa é uma forma de implementar, porém existe um método bem melhor, bem mais interessante quando nós trabalhamos com o gRPC, que é a utilização de streaming. Então nós vamos aqui, para exemplificar, criar um novo método no nosso serviço, que será o método getStockPriceServerStreaming, e a diferença que nós teremos em relação ao método unário é que nós agora vamos retornar um streaming e é isso que caracteriza um método do tipo serverStreaming, nós não retornamos uma única resposta, nós retornamos um streaming com várias mensagens desse tipo específico, do tipo stockResponse. Vamos salvar aqui o arquivo .proto, vamos fazer o build da solution, beleza, ele está concluindo aqui, agora nós vamos até o nosso service e nós vamos fazer o override desse novo método, então vamos aqui dar um public override, get Stock Price Server Streaming, eu vou remover essa implementação aqui, onde ele faz simplesmente uma chamada a classe base, vou fazer um formate e aqui, onde ele faz simplesmente uma chamada à classe base.

**[01:26]** Vou fazer um formato. E aqui nós já podemos observar algumas diferenças. A primeira dessas diferenças é que nós não temos um tipo específico para ser retornado. Nós retornamos somente uma task, já que nós estamos trabalhando aqui com o método assíncrono. Diferente do método onário, porque no método onário nós retornamos uma task de stock response, então nós recebemos o request, processamos e retornamos uma mensagem do tipo stock response, aqui nós podemos retornar várias mensagens, nós inclusive não sabemos quantas mensagens nós vamos retornar, e é por isso que nós recebemos aqui como parâmetro um response stream, então sempre que nós tivermos uma nova mensagem, nós escrevemos nesse stream e o nosso client vai receber. E é dessa forma que nós trabalhamos com server streaming. Existem alguns casos em que nós recebemos o request, nós precisamos processar muitas informações, precisamos retornar uma resposta muito grande, então às vezes nós podemos quebrar essa resposta em vários pedaços e retornar em um stream. Após nós retornar em um stream.

**[02:31]** Após nós retornarmos todas as mensagens, nós saímos do método e a chamada é finalizada com sucesso. No nosso caso, nós não temos isso, porque nós queremos, por exemplo, a cada dois segundos, retornar o preço da ação por tempo indeterminado. Para nós fazermos isso, nós evidentemente teremos aqui um loop, você com certeza já presumiu isso, mas nós precisamos saber o momento de parar. E o momento de parar aqui nesse caso será quando o client interromper a chamada. Então nós vamos definir em primeiro lugar dessa forma. Um while, onde nós vamos consultar aqui o context e esse context possui um cancellation token. E nós podemos verificar se foi solicitado o cancelamento desse request através do isCancellationRequested. Então, enquanto não houver uma solicitação de cancelamento, passa o seguinte processamento.

**[03:21]** E o processamento aqui vai ser bem simples. Nós iremos utilizar aqui um método assíncrono. Então, eu vou colocar aqui essa palavra-chave async no meu método. E nós vamos utilizar o nosso responseStream para escrever a mensagem. responseStream.sendWrite, na verdade, writeAsync. E o próprio Copilot aqui, o próprio copilot, melhor dizendo, já sugeriu a implementação. Ele sugeriu que a gente escrevesse aqui um getStockPrice, lembrando que esse valor aqui ele é aleatório e é justamente isso que nós queremos. Então, a cada dois segundos nós queremos que seja enviado uma mensagem, que seja enviado o preço da ação e nós escrevemos essa mensagem seja enviado o preço da ação e nós escrevemos essa mensagem no nosso response stream não podemos esquecer do nosso task delay então vamos colocar aqui task delay no nosso caso de dois segundos beleza dessa forma nós já desenvolvemos o nosso server nosso server está pronto a cada dois segundos nós iremos receber o nosso getStockPrice. Então vamos executar aqui essa aplicação, nós vamos agora navegar até o Postman, eu vou dar um reload aqui no nosso arquivo proto e ele já mostra aqui para nós o nosso GetStockServerStream. Vamos enviar essa mesma mensagem, Petri4, vou dar aqui um invoke, agora nós vamos observar as respostas, observe que nós estamos recebendo aqui basicamente a cada 2 segundos uma mensagem nova com um valor diferente, vamos observar aqui no nosso server que ele também loga através do tempo que ele está enviando e é assim que nós trabalhamos com o server. Agora, quando nós não queremos mais receber essas mensagens, nós podemos simplesmente cancelar.

**[05:10]** Então, nós cancelamos aqui, a operação foi cancelada, o status é o status de cancelado, e ao voltarmos ao nosso server, nós temos aqui já que o server parou de processar, parou de fazer as requisições, ou parou de chamar aqui o GetStockPrice, porque nós estamos olhando o CancellationToken, nós vimos que foi cancelado essa requisição, certo? Então, essa é uma das formas de nós trabalharmos com o Server Streaming, porém, se nós esperarmos o cliente finalizar, nós iremos receber esse status de Cancelled. Geralmente, a gente trabalha com algo um pouquinho mais determinístico. Nós podemos trabalhar com timeout, que aqui no caso do gRPC nós chamamos de deadline. Ou então nós poderíamos ter uma lógica que seria contar a quantidade de iterações que nós já fizemos até o momento e ter um número máximo de iterações.

**[06:02]** Então nós poderíamos ter aqui, deixa eu parar a execução, nós poderíamos ter um const int max, eu vou colocar aqui como sendo 5, por exemplo, e aqui eu vou ter um var iterations que vai começar como 0, e aqui no meu while eu vou ter o seguinte, enquanto não foi solicitado o cancelamento, e iterations é menor do que max, agora basta eu atualizar aqui o meu iterations simplesmente fazer um implement aqui nele e perfeito agora nós, caso a gente não cancele a requisição antes dessa quantidade máxima de iterações a chamada será concluída com sucesso após 5 iterações então vamos executar aqui novamente. Beleza. Agora nós vamos invocar este método.

**[06:51]** Nós já temos aqui 2 mensagens, 3 mensagens, 4 mensagens, 5 mensagens. E agora sim, a chamada foi finalizada. Essa é uma das formas. E nós, como eu já mencionei, podemos trabalhar também com deadline. Porém, nós vamos deixar esse assunto para a nossa próxima aula. Vejo você lá.

---

← [Implementando o client em Node](../m04-modelos-de-comunicacao/f407-m04-a03-implementando-o-client-em-node.md) · [Deadline](../m04-modelos-de-comunicacao/f407-m04-a05-deadline.md) →
