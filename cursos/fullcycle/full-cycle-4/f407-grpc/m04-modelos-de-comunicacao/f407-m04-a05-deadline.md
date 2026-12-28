---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Modelos de comunicação"
aula: 5
titulo: "Deadline"
duracao: "08:03"
status: transcrita
conteudo_id: 15709
video_id: "814ae93d-5dad-4e8f-9a3f-8ea676fa7ad5"
temas: []
---

# Deadline

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Modelos de comunicação](f407-m04-modelos-de-comunicacao.md)

← [Server Streaming - Parte 1](../m04-modelos-de-comunicacao/f407-m04-a04-server-streaming-parte-1.md) · [Server Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a06-server-streaming-parte-2.md) →

## Transcrição

**[00:00]** Pessoal, sempre que nós trabalhamos com comunicação entre sistemas, seja a sua aplicação fazendo uma consulta no banco de dados, ou então uma aplicação client fazendo uma chamada REST a uma outra aplicação server, nós precisamos nos preocupar com timeout. Nós não queremos que o nosso client fique por tempo indeterminado esperando uma resposta. Às vezes o server está indisponível, não consegue processar aquela requisição, então nós queremos esperar por um tempo determinado e depois interromper a chamada. E no gRPC não é diferente. Nós precisamos também nos preocupar com timeout. Porém aqui, ele chama o timeout de deadline. É simplesmente um nome diferente. Tem uma diferencinha aqui bem simples que você já vai entender. Quando nós falamos em timeout, nós estamos falando de um período de tempo específico.

**[00:46]** Então, nós poderíamos colocar aqui um timeout de 60 segundos. Então, depois de 60 segundos após o envio da requisição, caso o server não conseguiu processar aquela requisição, a chamada é interrompida. Agora, quando nós falamos em deadline, nós estamos falando de um horário específico. Então ao invés de nós definirmos aqui o timeout como sendo esse espaço de tempo, nós definimos um deadline como sendo, por exemplo, aqui agora é meio-dia e 49, então eu poderia colocar aqui meio-dia e 50 já virou aqui para 50 então meio dia e 50 e 10 segundos ou seja, após essa data, após esse horário específico, o nosso server não precisa mais continuar processando porque o client não espera mais receber nenhuma resposta, certo?

**[01:38]** Então essa é a diferença entre timeout e deadline, sempre que nós precisarmos enviar o deadline para uma chamada RPC nós precisamos calcular a data e a hora atual, mais o timeout ou então em alguns cenários como por exemplo aqui no caso de nós obtermos o preço de uma determinada ação, não faz sentido nós consultarmos o preço após o fechamento da bolsa, por exemplo então nós definimos ali o horário 5 horas da tarde, não sei se é a 5 ou se é a 6, mas vamos supor que sejam 5 horas da tarde e esse é o horário máximo. Nós não colocamos um timeout, nós simplesmente colocamos aquele horário específico, certo? Então nós vamos agora entender como isso funciona na prática, do lado do servidor em primeiro lugar. Vamos aqui executar a nossa aplicação e no Postman nós temos uma função interessante que é a opção de setar aqui esse deadline. Nós podemos vir até settings e nós temos aqui connection timeout. Então como todos estão acostumados geralmente a trabalhar com timeout, o Postman já nos ajudou e ao invés de nós colocarmos uma determinada hora específica nós colocamos um timeout e o próprio Postman faz o cálculo do deadline.

**[02:48]** Então nós podemos colocar aqui, por exemplo, 8 segundos, mas nós precisamos passar aqui em milissegundos, então nós vamos colocar 8 mil. 8 mil. Vamos fazer aqui o nosso invoke. Nós estamos recebendo as mensagens. Recebemos duas, três, quatro e operation Timeout. Agora nós tivemos aqui o timeout da nossa operação. Antes de nós recebermos de fato a nossa última mensagem. Observe que o status de erro que ele nos retorna é o status 4, que significa Deadline Exceeded. Não precisa se preocupar porque nós iremos passar por todos esses status de erro mais adiante. A ideia aqui é que a nossa operação foi interrompida por Timeout. Aqui o nosso server também parou de executar porque nós tivemos aqui também um Cancellation Requested.

**[03:38]** Quando a operação dá Timeout, esse Cancellation Requested aqui é acertado como sendo igual a True e é por isso que nós não continuamos executando o nosso método beleza, agora nós podemos colocar uma tratativa nós podemos verificar se o deadline está próximo aqui do lado do servidor para não, para que não haja esse deadline exceeded no nosso caso, em que nós não temos um processamento ali determinado nós estamos simplesmente retornando os preços através do tempo até que chegue esse deadline. Então, ao invés de nós retornarmos esse status de erro, nós podemos verificar quando o deadline está se aproximando, então sair do método e retornar o status de ok e a operação é concluída com sucesso. Nós podemos então aqui no nosso server criar uma variável deadline, eu vou chamar de deadline.

**[04:30]** Deadline, opa, coloquei errado aqui de novo. Agora sim, vamos acessar o nosso context e nós temos aqui deadline e esse deadline ele é do tipo datetime. Então deixa eu verificar aqui se dá para nós observarmos o tipo Deadline DateTime. Beleza. Nós vamos então fazer o seguinte, para nós termos ali um tempo de sobra, eu vou colocar um AddSeconds e vou colocar menos 3 segundos, ou seja, eu estou setando esse Deadline aqui, essa variável, para ser 3 segundos antes do Deadline que nós estamos de fato recebbendo ou seja, se nós estamos recebendo um deadline de 8 segundos do nosso server nós queremos ter tempo suficiente de nós sairmos desse while aqui e retornarmos com sucesso então eu adiciono o "-3", a nossa variável e agora nós vamos colocar mais uma condição nós vamos colocar aqui e datetime, o tc now é menor do que deadline então dessa forma nós vamos finalizar com sucesso antes de fato atingirmos esse deadline enviado vamos executar novamente a nossa aplicação beleza vamos voltar aqui no postman e agora eu vou fazer um invoco novamente com os mesmos 8 segundos de deadline três mens, e agora ele retornou aqui um status de ok, observa o status 0, e ele colocou aqui como call completed.

**[05:53]** Então nós não esperamos que de fato atingisse o deadline, então fosse retornado uma mensagem de erro. Não, nós finalizamos antes do deadline acontecer, certo? Então sempre que você for desenvolver o seu server, principalmente se você estiver trabalhando com streaming, pense nesse deadline, mas esse deadline não é só para métodos de server streaming, client streaming, não, para qualquer método, tá? Até mesmo o método unário, nós poderíamos aqui configurar ou verificar esse deadline e nós poderíamos inclusive fazer o seguinte, caso esse deadline ele seja muito pequeno e a gente saiba que não dá tempo de processar nada nesse espaço específico nós já poderíamos de imediato retornar uma mensagem de erro retornar ali por exemplo um deadline exceeded, inclusive nós podemos fazer isso, eu posso verificar aqui se esse deadline ele é menor do que do que datetime now do que esse UTC now.

**[06:53]** Vamos aqui verificar. Se deadline é menor do que UTC now nós vamos retornar um erro e nós retornamos erro através de uma exceção do tipo RPC exception. Nós vamos ver com detalhes essas exceções do tipo RPC, porém, nós já vamos colocar aqui essa daqui que é o default cancel. Então nós vamos colocar aqui default cancel, podemos colocar uma mensagem de erro também. Tempo limite insuficiente. Vamos colocar dessa forma. Então, antes mesmo de nós processarmos, nós verificamos que o deadline é muito curto, que não dá tempo de nós fazermos nada e nós já retornamos uma mensagem de erro. Então, nós vamos aqui novamente executar. E agora, para nós simularmos esse erro, basta nós colocarmos aqui um valor menor do que 3 segundos.

**[07:43]** Eu vou colocar 2 segundos e vou fazer o invoke invoke e beleza, operation cancelled, nós cancelamos antes mesmo de retornar qualquer mensagem porque o tempo não era suficiente com isso nós finalizamos a implementação do lado do servidor, na próxima aula nós iremos criar a implementação do lado do client, vejo você lá

---

← [Server Streaming - Parte 1](../m04-modelos-de-comunicacao/f407-m04-a04-server-streaming-parte-1.md) · [Server Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a06-server-streaming-parte-2.md) →
