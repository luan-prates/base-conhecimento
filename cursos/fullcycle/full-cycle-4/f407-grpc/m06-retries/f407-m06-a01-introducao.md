---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Retries"
aula: 1
titulo: "Introdução"
duracao: "04:06"
status: transcrita
conteudo_id: 15817
video_id: "a0b7fc9a-cc1c-4abd-888c-9e92695d90a9"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Retries](f407-m06-retries.md)

← [Tratativa de Erros - Client Side](../m05-tratativas-de-erros/f407-m05-a05-tratativa-de-erros-client-side.md) · [Transparent Retry](../m06-retries/f407-m06-a02-transparent-retry.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais um módulo aqui do nosso curso, onde nós falaremos sobre retries. Bom, quando nós desenvolvemos uma aplicação, nós precisamos sempre levar em consideração o fator da resiliência, ou seja, a capacidade que a nossa aplicação tem de se recuperar de determinadas falhas, geralmente falhas transientes ou temporárias. E quando nós trabalhamos com o gRPC, um dos mecanismos para nós deixarmos a nossa aplicação mais resiliente são os retries, são as políticas de retentativa. E nós temos aqui um fluxo, uma imagem que mostra mais ou menos como o retry funciona. Nós temos a nossa aplicação que possui uma política de retentativas, então nós enviamos uma determinada mensagem, nós estabelecemos uma comunicação com um gRPC server, por exemplo.

**[00:50]** Nós temos aqui o gRPC client, que é responsável por fazer o envio dessa mensagem, porém, na primeira tentativa do envio da mensagem, o nosso servidor retornou aqui uma mensagem de erro, um status de erro, e não foi possível processar a mensagem. Como nós temos uma política de retry configurada, então o nosso client, o client do gRPC, automaticamente reenviou aquela mesma mensagem. E nesse caso, o servidor foi capaz de nos retornar um status de sucesso, foi capaz de processar aquela mensagem com sucesso. Portanto, não há necessidade de nós enviarmos novamente a mesma mensagem, porque ela já foi processada. Observe que esse mecanismo de retry acontece aqui no gRPC Client, que é diferente da nossa application.

**[01:38]** Então, a application é aquilo que nós desenvolvemos, são os métodos com as lógicas de negócio que nós desenvolvemos, são os nossosodos com as lógicas de negócio que nós desenvolvemos são os nossos senders esse de RPC cliente aqui considere como sendo o package do de RPC que nós estamos utilizando lá na nossa aplicação então todos esses mecanismos de retry eles acontecem aqui dentro do de RPC cliente dentro do package basta nós configurarmos a retry policy. E nessa retry policy nós vamos colocar aqui alguns parâmetros como por exemplo a quantidade de retentativas. Não faz sentido nós tentarmos a mesma chamada com os mesmos parâmetros várias vezes, mais de 10 vezes ou indefinidamente. Não, nós precisamos tentar ali um número limitado de vezes, três, quatro vezes, então nós desistimos.

**[02:29]** E também não são todos os erros que nós devemos aplicar o retry. Imagina, nós temos ali um request que não está bem formatado, ele está mal formatado, possui algo que vai contra as regras de negócio estabelecidas para a nossa aplicação. Faz sentido nós enviarmos 10 vezes essa mensagem? Não faz o menor sentido. Então no momento em que o server nos retorna um erro de argumento inválido, por exemplo, nós não queremos que essa mensagem seja reenviada, nós queremos interromper ali naquele mesmo momento. Porém existem alguns erros, por exemplo, o internal ou o erro desconhecido, onde talvez o que aconteceu ali foi simplesmente uma instabilidade na rede e a nossa aplicação não conseguiu se conectar com o banco de dados, com o broker de mensageria, ou então a nossa aplicação está sobrecarregada, ou então nós tivemos um erro de concorrência, que é aquele erro aborted. Nesses casos, aí faz sentido nós esperarmos alguns instantes e então reenviarmos a mensagem novamente, porque talvez o nosso server consiga processar aquela mensagem com sucesso.

**[03:34]** E tudo isso fica definido aqui nessa retry policy, certo? Bom, na próxima aula nós vamos entender que já existem alguns mecanismos de retry que não dependem da nossa política de retry configurada na aplicação. O próprio package do gRPC já faz algumas retentativas que são transparentes para nós, inclusive esse mecanismo de retry chamado de transparent retry retry transparente. Nós falaremos sobre esses cenários específicos na próxima aula. Eu espero que você esteja animado, vejo você lá!

---

← [Tratativa de Erros - Client Side](../m05-tratativas-de-erros/f407-m05-a05-tratativa-de-erros-client-side.md) · [Transparent Retry](../m06-retries/f407-m06-a02-transparent-retry.md) →
