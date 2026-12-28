---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Retries"
aula: 2
titulo: "Transparent Retry"
duracao: "08:44"
status: transcrita
conteudo_id: 15818
video_id: "8edf95c7-b9d2-4620-8777-2fef9b048d2a"
temas: []
---

# Transparent Retry

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Retries](f407-m06-retries.md)

← [Introdução](../m06-retries/f407-m06-a01-introducao.md) · [Politica de Retry](../m06-retries/f407-m06-a03-politica-de-retry.md) →

## Transcrição

**[00:00]** Pessoal, numa chamada de RPC, nós temos basicamente quatro componentes aqui em bem alto nível. Nós temos primeiro o Client Application, que foi aquilo que nós desenvolvemos em Node, nos módulos anteriores, onde nós simplesmente criamos a nossa mensagem e pedimos para o client do RPC enviar essa mensagem através da rede. Então, a lib do RPC recebe essa mensagem, faz ali o processo de serialização da mensagem e envia para o server através da rede. Quando a mensagem chega aqui na nossa aplicação do lado do server quem recebe essa mensagem é a lib do gRPC server que faz ali o parse da mensagem e então entrega para o nosso handler aqui em server application, considerando aquilo que nós desenvolvemos ali no C Sharp considerando aquilo que nós desenvolvemos ali no C Sharp.

**[00:46]** Então, aquilo que nós desenvolvemos no C Sharp é o server application. E existem três pontos em que pode acontecer um erro de comunicação, um erro na nossa chamada. O primeiro ponto é aqui na lib do gRPC, que acontece quando a nossa chamada nem mesmo sai do client, nem mesmo é enviada para o server. Um segundo ponto onde um erro pode acontecer é aqui na lib do gRPC. A chamada chega somente até essa lib, porém ela não é entregue ao nosso render. E por fim, claro, existe o cenário em que o erro acontece aqui dentro de server application. Seja uma exceção ou um erro que nós validamos ali o request, então nós retornamos o status de erro, ou então uma exceção que nós não tratamos aqui em server application.

**[01:33]** Nesse último cenário do server application, não existe o que nós chamamos de retry transparente, que é o retry que acontece pelo próprio client, que o próprio client faz sem nós configurarmos uma retry policy. Nesses casos de server application, só acontecerá o retry caso a gente tenha uma política de retry que permita que aquela mensagem seja enviada novamente. Agora, para os dois primeiros cenários, o cenário 1 e o cenário 2, o próprio client do gRPC, sem nós configurarmos nada, pode executar algumas retentativas, tá? Bom, é importante que a gente saiba que essas retentativas aconteçam, tá? Porém, isso daqui já está implementado, não vai precisar muito da nossa atuação. No primeiro cenário, onde a chamada lá nem mesmo sai do gRPC client lib, acontece geralmente por algum problema no load balance.

**[02:31]** E esse daqui é um ponto que nós não vamos entrar aqui em detalhes, porque não está no escopo do curso abordar o load balancing aqui em gRPC, mas eu vou simplesmente dar um overview. Aqui em gRPC nós podemos utilizar load balancing do lado do client, então nós não precisamos de ter um intermediário geralmente nós temos nas nossas aplicações REST é bem comum que a gente tenha um load balancer do lado do server que vai resolver para o back-end que esteja disponível ou que tenha menos requisições enfileiradas aqui no gRPC nós podemos ter esse cenário, mas nós temos um cenário em que o load balancing pode acontecer do lado do client. Então o client pode ter ali um target, um DNS, que ele vai enviar para o servidor de DNS.

**[03:18]** Esse DNS vai retornar uma lista de IPs que são resolvidos para aquele nome específico, para aquele DNS name específico então o client application na verdade o client lib, aqui o gRPC client lib vai escolher um daqueles IPs para enviar a sua chamada e aqui ele pode aplicar diversas diversas lógicas de load balance, ele pode aplicar o round robin, ele pode escolher um daqueles IPs e sempre enviar para aquele IP se ele estiver disponível, enfim, existem algumas policies de load balancing que nós podemos configurar. Existe também um outro tipo de load balancing que é o load balancing que eles chamam de look aside load balancing, onde o nosso client vai consultar esse carinha aqui e esse look aside load balancer é responsável por dizer qual é o server aqui do lado do back-end que está disponível para receber chamadas.

**[04:16]** Então primeiro o client envia para o load balancer, o load balancer de acordo com as regras definidas aqui dentro, escolhe um server disponível e retorna com esse server para o client. Então o client estabelece uma comunicação com esse server. Observe aqui o passo 1, passo 2, comunicação entre o client e o server, e depois o server retorna uma resposta. Porém, é claro que pode haver situações, podem ter aqui cenários onde esse load balancer aqui, ele não retorna nenhum server. haver situações, podem ter aqui cenários onde esse load balancer aqui ele não retorna nenhum server. Às vezes é porque não tem nenhum server disponível, às vezes é porque existe um circuit breaker acontecendo aqui, os servers estão com algum problema, aconteceu algum problema, ou então há uma sobrecarga muito grande de trabalho, então o load balancer diz que não há nenhum server disponível e pede para que o cliente não envie nenhuma requisição.

**[05:08]** Então em alguns cenários pode acontecer o retry. O retry vai acontecer quando o load balancer aqui, o look aside load balancer, retorna um erro do tipo transiente. Às vezes os servers estão com uma determinada sobrecarga de trabalho, mas o cliente pode enviar daqui a alguns segundos a mensagem e então já haverá algum server disponível. Nesse caso, o retry se aplica e a lib do gRPC fará o retry de forma automática sem que a gente tenha um retry policy. Porém, no caso de um circuit breaker em que não pode haver mais requisições, existe algum problema aqui do lado do back-end esse load balancer ele vai enviar um sinal de drop ou seja, descarta essa requisição nesse caso o client vai descartar a mensagem e não vai enviar aquela mensagem novamente vai simplesmente interromper o processo ali naquele momento, certo?

**[06:02]** então nesse cenário no cenário de erro transiente, que o load balancer envia um erro transiente, o gRPC client lib vai fazer a retentativa. Caso o load balancer envia um drop, nesse caso, não há retentativas e a chamada é interrompida aqui mesmo, sem chegar no server, beleza? Então, temos esse cenário aqui em que a chamada é interrompida do lado do client, mas nós temos também, opa, voltei aqui, nós temos também o cenário em que o load balancer retorna com o serviço válido, a mensagem é enviada, porém acontece algum problema no meio do caminho. Às vezes a conexão é interrompida no meio do caminho, então nesse caso nós também temos a retentativa.

**[06:51]** Sempre que há essa interrupção, às vezes o client tem o IP do server, tenta se comunicar, tenta estabelecer uma comunicação, porém acontece algum problema nesse processo. Nesse caso, a Libby vai retentar, ela vai efetuar aqui a retentativa. Agora, quando a comunicação é estabelecida com sucesso e o cliente começa a enviar a mensagem, a mensagem chega aqui, porém não chega no server application a uma retentativa. Nesse caso, a Libby fará somente uma retentativa. Nesse caso, a Lib fará somente uma retentativa. Mas aí você pode se perguntar, como o client sabe que a mensagem chegou até aqui no ponto 2 e não chegou no ponto 3? Bom, existe um cenário que é quando há uma sobrecarga aqui na rede.

**[07:40]** Há uma sobrecarga na rede e o stream deve ser interrompido. Nesse caso, quando o stream é interrompido, a mensagem começou a ser enviada, porém, houve essa interrupção do stream e nesse caso o client recebe um sinal, ele recebe um frame que indica que o stream foi interrompido por causa dessa sobrecarga aqui na rede. Então, nesse caso, o client sabe que a mensagem chegou até a lib aqui do lado do server, porém não bateu na application. Beleza? Então, nesse caso, como eu mencionei, haverá uma única retentativa e depois será aplicada a lógica de retry que nós configuramos na aplicação. Caso haja uma policy de retry, se essa policy de retry que nós configuramos na aplicação. Caso haja uma policy de retry, se essa policy de retry permitir retentativas para esse cenário específico, então essas retentativas acontecerão.

**[08:34]** Beleza? Agora aqui, erros no server application vai depender da nossa policy de retry, sobre a qual nós falaremos na próxima aula. Vejo você lá.

---

← [Introdução](../m06-retries/f407-m06-a01-introducao.md) · [Politica de Retry](../m06-retries/f407-m06-a03-politica-de-retry.md) →
