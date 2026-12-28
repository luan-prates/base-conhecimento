---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Modelos de comunicação"
aula: 6
titulo: "Server Streaming - Parte 2"
duracao: "07:42"
status: transcrita
conteudo_id: 15710
video_id: "51ec470c-2e97-491a-a4d5-1f4d3b1fe261"
temas: []
---

# Server Streaming - Parte 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Modelos de comunicação](f407-m04-modelos-de-comunicacao.md)

← [Deadline](../m04-modelos-de-comunicacao/f407-m04-a05-deadline.md) · [Client Streaming - Parte 1](../m04-modelos-de-comunicacao/f407-m04-a07-client-streaming-parte-1.md) →

## Transcrição

**[00:00]** Pessoal, nessa aula nós iremos atualizar a nossa aplicação Client, adicionando aqui uma chamada ao método Server Streaming que nós já implementamos lá do lado do servidor. O primeiro passo é nós atualizarmos o arquivo Proto com o método que nós adicionamos, que é o método GetStockPriceServerStreaming. Vamos copiar aqui a definição do lado do server e colar no lado do Client. Beleza, Já temos o nosso arquivo pronto, atualizado. E agora nós podemos, de fato, trabalhar aqui na nossa implementação. Eu já deixei o nosso server rodando, então quando nós tivermos a implementação pronta, nós já podemos testar. Vamos voltar aqui no Visual Studio Code. Nós faremos o seguinte, primeiro eu vou extrair esse request daqui, vou colocar uma variável, porque nós vamos reutilizar essa variável, reutilizar esse mesmo request para o nosso exemplo com server streaming.

**[00:56]** Nós vamos utilizar aqui o nosso client para fazer a invocação do método getStockPriceServerStreaming, passando aqui o nosso request. Até agora a mesma coisa, porém para server streaming nós não passamos uma função de callback. Nós iremos na verdade receber aqui um objeto eu vou chamar esse objeto de call e através desse objeto nós conseguimos ouvir aos eventos e manipular esses eventos nós queremos por exemplo logar a mensagem que nós vamos receber do server portanto, basta nós capturarmos os eventos do tipo data esses eventos aqui são as mensagens que o server está nos enviando. E agora sim nós passamos para uma função de callback, onde nós recebemos aqui o nosso response ou message, seja lá qual for o nome que você preferir. Nós vamos simplesmente fazer um console.log aqui, igual nós fizemos para o método unário. Para diferenciar, vamos só colocar aqui o nary, beleza?

**[01:45]** E aqui nós vamos colocar server stream perfeito e agora nós já teremos aqui o log das nossas mensagens, porém nós precisamos também capturar os erros, quando acontecer qualquer erro nós queremos tratar esse erro e para isso nós precisamos ouvir aos eventos ou capturar os eventos do tipo error. Nós vamos aqui então receber os detalhes do erro. No nosso caso nós vamos simplesmente exibir a mensagem, simplesmente fazer o log da mensagem. Nós vamos colocar aqui erro como parâmetro. Então a mensagem será houve um erro na transmissão de mensagens e a call foi finalizada, e depois nós mostramos os detalhes do erro, stack trace e assim por diante, beleza?

**[02:31]** Quando acontece qualquer erro, a transmissão é interrompida, a call é finalizada. Agora, se a nossa call foi finalizada com sucesso, ou mesmo com erro também, nós queremos visualizar o status, porque nós estamos manipulando aqui o erro, estamos manipulando as mensagens que nós recebemos, porém nós não temos aqui um lugar para nós capturarmos o status de finalização dessa call. Então nós faremos o seguinte, nós vamos ouvir aos eventos do tipo status, e aqui em status nós receberemos o status de finalização dessa call. Para o caso aqui dos erros, nós teremos esse status aqui dentro de erro também, mas para os casos de sucesso, nós não iremos receber nada aqui em data, além das próprias mensagens, e aí nós podemos fazer alguma tratativa aqui para identificar o status da chamada.

**[03:25]** Então nós vamos simplesmente logar também. Nós vamos visualizar esse status aqui, qual finalizada com sucesso. Agora existe um outro evento também que indica que o server parou de transmitir mensagens, que é o evento de end, o evento do tipo end. Então nós teremos aqui qual, on end, nós não iremos receber nenhum parâmetro, function, e nós vamos simplesmente colocar um log aqui, o server parou de transmitir as mensagens. Então esses daqui são os eventos que nós utilizamos, nós podemos trabalhar com o server streaming dessa forma, do lado do client, e agora nós vamos testar, vamos aqui entender como isso funciona. Porém, tem um detalhe aqui importante que é a parte de deadline falamos sobre deadline na aula anterior vimos como funciona do lado do server porém nós precisamos também entender como funciona do lado do client para isso nós iremos aqui definir o nosso deadline então vamos colocar aqui Deadline. Você já entendeu a diferença entre Deadline e Timeout.

**[04:26]** Deadline é uma data, uma hora no futuro a partir da qual nós não iremos receber mais mensagens. O cliente não espera receber mais mensagens após esse horário definido no Deadline. Então nós vamos começar aqui criando uma nova data. Que é a data atual. Porém nós precisamos de uma data no futuro. Então nós iremos adicionar alguns segundos. Vamos setar aqui seconds. Nós vamos pegar os próprios segundos aqui da data atual. Então get seconds. E vamos somar por exemplo com 8 segundos. Então o nosso deadline será a data e a hora atual mais 8 segundos. Beleza? E agora nós precisamos passar esse deadline como parâmetro. E os parâmetros que nós utilizamos para configurar uma chamada são passados aqui como segundo parâmetro da nossa chamada. Primeiro nós passamos o request. Quando nós queremos alterar algum parâmetro qualquer, algum option qualquer nós passamos essas options aqui dentro e por fim nós teremos o nosso callback, então colocamos aqui o deadline para o método unário, eu expliquei para vocês que nós temos deadline também para os métodos unários e nós vamos colocar aqui esse mesmo deadline para o nosso server stream.

**[05:45]** Então, beleza. Vamos testar aqui e verificar se isso funciona. Eu vou abrir um novo terminal e vou executar a aplicação client. Nós recebemos aqui primeiro uma mensagem do nosso server stream, depois uma mensagem do método unário, e então nós temos aqui a nossa call finalizada com o status zero. O status zero é o status de sucesso. E depois nós recebemos aqui o evento do tipo end, dizendo que o server parou de transmitir as mensagens. Beleza. Temos aqui um cenário de sucesso, porém nós agora queremos simular um cenário de erro, quando acontece um erro na transmissão de mensagens. Para isso, nós podemos colocar aqui um deadline bem curto, já que nós temos uma tratativa lá do lado do server que nós adicionamos na aula anterior, que quando nós enviamos um deadline menor do que 2 ou 3 segundos, deixa eu verificar aqui, nós temos aqui menor do que 3 segundos, então vamos simular esse cenário, vou colocar aqui mais 2, para garantir que nós estamos dentro desses 3 segundos, e eu vou agora executar novamente o nosso client e nós podemos observar o seguinte, nós temos aqui a mensagem houve um erro na transmissão de mensagens e a qual foi finalizada, aqui nós temos todos os detalhes do erro, ele mostra inclusive o status do erro, mostra aqui um stack trace, algumas outras informações e depois nós temos também o evento do erro, mostra aqui um stack trace algumas outras informações e depois nós temos também o evento do tipo status, nós temos aqui qual finalizada com status 1 beleza, e por fim o server parou de transmitir mensagens acaba que nós verificamos aqui um cenário onde nós recebemos todos os eventos nesse caso nós não recebemos simplesmente

**[07:26]** o data, mas no caso de sucesso nós já vimos aqui o recebimento das mensagens ou dos eventos do tipo data. Então, é dessa forma que nós trabalhamos com o server streaming do lado do client. Eu espero que você tenha gostado dessa aula. Vejo você na nossa próxima aula.

---

← [Deadline](../m04-modelos-de-comunicacao/f407-m04-a05-deadline.md) · [Client Streaming - Parte 1](../m04-modelos-de-comunicacao/f407-m04-a07-client-streaming-parte-1.md) →
