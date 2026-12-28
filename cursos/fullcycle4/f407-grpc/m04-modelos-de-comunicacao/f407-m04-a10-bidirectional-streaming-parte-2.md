---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Modelos de comunicação"
aula: 10
titulo: "Bidirectional Streaming - Parte 2"
duracao: "06:47"
status: transcrita
conteudo_id: 15714
video_id: "fcb30c74-c4b2-4961-b71c-703ea0aa88f3"
temas: []
---

# Bidirectional Streaming - Parte 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Modelos de comunicação](f407-m04-modelos-de-comunicacao.md)

← [Bidirectional Streaming - Parte 1](../m04-modelos-de-comunicacao/f407-m04-a09-bidirectional-streaming-parte-1.md) · [Introdução](../m05-tratativas-de-erros/f407-m05-a01-introducao.md) →

## Transcrição

**[00:00]** Pessoal, já estou com a aplicação Client aqui aberta, porém antes de nós de fato criarmos a chamada ao método de streaming bidirecional, eu gostaria de mostrar para vocês uma alteração que eu realizei aqui no projeto. Nós tínhamos antes a função main que possuía todas as três chamadas, tudo isso em uma única função. Já estava ficando uma função bem grande, meio confusa, por isso eu quebrei essa função main e outras três funções. Então agora nós temos aqui a chamada unária nessa função específica, a de server streaming nós temos aqui nessa outra função, e por fim nós temos a de client streaming. Agora basta nós criarmos uma outra função para o streaming bidirecional. E eu também coloquei essas variáveis aqui, esses objetos, de forma global, fora dessas funções, para que a gente consiga aproveitar essas instâncias dentro das demais funções.

**[00:51]** Então vamos lá, nós vamos criar a nossa function. Function que será BidirectionalString. Eu sugiro aqui que você pause a aula e que você tente criar a sua própria implementação, assim como eu sugeri para a aula anterior. Você já sabe como trabalhar com o Client Streaming e com o Server Streaming do lado do Client, por isso não vai ser nenhum segredo você trabalhar aqui com o Streaming bidirecional. Porém, nessa implementação, eu farei uma leve alteração. Aqui na parte de Client Streaming, nós estamos lendo de um arquivo, então todas as mensagens, elas vêm de um arquivo. Agora nós vamos utilizar ainda, de novo, o Readline, porém o nosso input não será o File Stream, será o próprio terminal. Agora nós vamos digitar no terminal as mensagens.

**[01:45]** as mensagens. Então eu sugiro que você dê uma pesquisada, que você tente implementar por conta própria e depois você volte aqui e visualize e entenda a minha implementação. Vamos lá. Nós iremos aqui na parte do server, em server streaming, copiar toda essa lógica, toda essa chamada porque nós realmente não teremos aqui basicamente nenhuma alteração. Nós precisamos evidentemente alterar o método, eu já alterei o arquivo proto com o nosso novo método que é o RPC GetStockPrice by Bidirectional Streaming, então deixa eu copiar o nome desse método e deixa eu atualizar aqui, lembrando de colocar em KML Case. Ok, nós não temos esse request aqui, nós vamos enviar mensagens através do stream e nós não vamos passar um deadline, porque nós vamos trabalhar aqui com o terminal de forma que quando nós não tivermos mais mensagens, a gente vai digitar por exemplo exit ou sair ou qualquer outra coisa, então o nosso call será interrompido vamos aqui também utilizar a mesma lógica agora para a parte de client stream.

**[02:46]** Nós vamos ter aqui o nosso readline. Então vamos aqui criar rl igual a readline create interface e nós ao invés de recebermos aqui um file stream nós iremos utilizar process.stdin, ou seja, iremos utilizar process.stdin, ou seja, a entrada padrão que no nosso caso é o próprio terminal. E é interessante esse readline, essa lib, porque nós podemos ter aqui um prompt. Então deixa eu só formatar aqui um pouquinho melhor. Beleza? Nós podemos colocar aqui prompt com uma mensagem para o usuário. Então nós vamos colocar aqui, digite a mensagem ou sair. Deixa eu colocar aqui entre parênteses ou sair para sair.

**[03:36]** Para não confundir, deixa eu tirar na verdade esses parênteses e colocar aspas duplas. Beleza, sair para sair. Porém, para que essa mensagem apareça para nós, nós precisamos também setar o output. E o nosso output será process.stdout que também, aqui nesse caso, é o próprio terminal. Então, nós já temos aqui o nosso readline que está lendo agora do nosso terminal e também está com o output como sendo o stdout, que é também o terminal. Agora, nós vamos fazer o seguinte, nós vamos copiar essa parte aqui também, porque não muda, está cada linha que nós lermos, nós queremos enviar essa mensagem, porque cada linha será a mensagem, e quando nós fecharmos o nosso stream, nós queremos também interromper a nossa chamada.

**[04:28]** Porém, a diferença aqui é que nós podemos ter uma linha que será a linha de saída. Então, nós precisamos verificar se line é igual a sair, que é o nosso código de saída. Sair. Nesse caso, nós faremosmos o seguinte nós vamos dar aqui um rl e close ou seja nós estamos fechando nosso ridline e nós vamos retornar e após nós fecharmos esse stream nós iremos aqui então para o evento de close iremos interromper a nossa chamada e eu acho que é isso eu acho que nós não temos aqui mais nada a ser alterado, eu vou só atualizar aqui essa mensagem para ao invés de server streaming ser bidirectional streaming. Vamos testar, agora nós precisamos testar para verificar se está funcionando, então deixa eu pegar essa função aqui e fazer a chamada dessa função, porém eu vou comentar as demais para não ficar muito bagunçado.

**[05:30]** O nosso server, se não me engano, já está rodando, já está rodando, então vamos abrir aqui um novo terminal e nós vamos agora executar node client.js. Vamos aguardar aqui que a gente tenha a mensagem, digite a mensagem, ou sair para sair sair e eu vou pegar uma mensagem daquele arquivo que está aqui na pastadeira. Então deixa eu copiar a primeira mensagem, colar aqui e enviar. E nós já recebemos aqui de volta a resposta do servidor com preço 166.11. E agora nós podemos continuar enviando mensagens. Então vamos enviar aqui essa segunda mensagem, recebemos aqui de novo o preço para essa segunda mensagem. Vamos enviar uma terceira mensagem e uma última mensagem, a mensagem de número 4. Então nós temos aqui esse modelo de ping pong.

**[06:18]** O client envia ping e o server responde com pong. E agora para nós sairmos, basta nós digitarmos sair. A nossa copa é finalizada com status de sucesso, que é o código 0, e nós temos aqui a última mensagem que indica que o server parou de transmitir mensagens. Então, nós acabamos de ver agora como funciona o streaming bidirecional. E com isso também finalizamos o estudo dos modelos de comunicação do gRPC. Eu espero que você tenha gostado, vejo você na nossa próxima

---

← [Bidirectional Streaming - Parte 1](../m04-modelos-de-comunicacao/f407-m04-a09-bidirectional-streaming-parte-1.md) · [Introdução](../m05-tratativas-de-erros/f407-m05-a01-introducao.md) →
