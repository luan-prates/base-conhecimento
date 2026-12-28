---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Produzindo mensagens"
aula: 4
titulo: "MaxInFlight"
duracao: "04:56"
status: transcrita
conteudo_id: 17353
video_id: "9c20b8a6-e070-4ee0-bca6-e96b73ebde9f"
temas: []
---

# MaxInFlight

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Produzindo mensagens](f419-m04-produzindo-mensagens.md)

← [Retries, MessageTimeout e MessageMaxBytes](../m04-produzindo-mensagens/f419-m04-a03-retries-messagetimeout-e-messagemaxbytes.md) · [Produtor Idempotente](../m04-produzindo-mensagens/f419-m04-a05-produtor-idempotente.md) →

## Transcrição

**[00:00]** A implementação de retry automático pelo produtor é muito interessante, é muito cômodo para nós desenvolvedores e é também muito importante para deixar a nossa aplicação mais resiliente, mais robusta. Porém isso vem com custo, nós temos alguns efeitos colaterais. Então imagine aqui o cenário onde nós temos o nosso producer, a nossa aplicação utiliza esse producer para enviar as mensagens e esse producer faz o buffering das mensagens e memória. Agora imagina que a gente tem acabado de fechar um lote, seja porque nós atingimos aquele tempo limite definido pelo linger ou então porque nós já atingimos o tamanho máximo do nosso lote. Bom, nesse caso o producer ele faz uma requisição ao broker. tentando aqui fazer o envio, a persistência desse lote. Porém, enquanto esse lote está sendo enviado, a nossa aplicação continua produzindo mensagens. E pode acontecer de nós formarmos aqui um segundo lote de mensagens, enquanto o primeiro lote ainda não foi entregue.

**[00:57]** Bom, nesse caso, o produtor não espera a entrega do primeiro lote. Ele vai fazer uma requisição imediatamente após esse lote ficar pronto, ele já faz uma requisição solicitando a persistência desse lote de mensagens. E bom, esse é o comportamento padrão. Nós podemos alterar isso. Mas nesse comportamento aqui, nós podemos ter um problema que é o seguinte. Nós temos dois lotes em flight, como nós chamamos, que estão sendo transmitidos. Porém, pode acontecer, por algum problema qualquer, algum problema de rede ou algum outro problema, nós podemos ter aqui que esse lote não foi entregue. Por algum motivo, essas mensagens não foram persistidas. Porém, o segundo lote que foi produzido depois pode, nesse caso, sim, ter sido entregue. E o problema que nós vamos ter é o seguinte. Nós vamos ter aqui esse primeiro...

**[01:48]** Esse segundo lote, melhor dizendo, sendo entregue aqui para a nossa partição e persistido. E aí como nós configuramos retry, nós vamos aqui entregar esse primeiro lote depois. Por quê? Porque nós fizemos um retry aqui desse primeiro lote, porém isso depois da entrega do segundo. E com isso nós ferimos aqui a ordem de entrega das mensagens. Agora as mensagens chegaram na nossa partição fora de ordem e se nós precisarmos da ordem das mensagens para processá-las, então nós temos um problema bem grande. Bom... A primeira coisa que nós pensamos aqui, que nós podemos imaginar que pode solucionar esse problema, é impedindo que o nosso produtor faça várias requisições simultâneas. O ideal seria, então, nesse cenário, que ele primeiro enviasse o primeiro lote, aguardasse a confirmação de recebimento por parte do broker e então enviasse o segundo lote. Caso houvesse algum erro aqui no envio do primeiro lote, ele faz a retentativa até ele conseguir. Conseguiu e sim, ele passa para o segundo lote, beleza? Enquanto isso, nosso buffer vai enchendo. Mas o que nos interessa aqui é que nós não podemos ter a alteração, né? Nós não podemos mudar a ordem das nossas mensagens. E bom, nós conseguimos atingir esse comportamento, tá? Nós conseguimos solucionar isso aqui na nossa aplicação fazendo o seguinte, nós temos o parâmetro max inflight.

**[03:12]** que a quantidade de mensagens que nós estamos transmitindo de forma simultânea. Então, se nós colocarmos aqui como um, nós temos essa garantia. Porém, nós temos um problema que, como você pode imaginar, é um problema de performance. Agora nós vamos ter um throughput bem menor, porque nós não estamos enviando os lotes em paralelo. E bom, Essa forma aqui era a única forma que nós tínhamos no passado de resolver esse problema, ou quando nós tínhamos ali as primeiras versões da Lib do Kafka. Mas agora nós já temos algumas outras formas mais interessantes, tá? Porque nós precisávamos também de uma forma de contornar aqui um outro problema que os rituais podem introduzir, que é o seguinte. Imagina que nós enviamos o primeiro lote, o primeiro lote foi persistido, porém, na hora de o broker nos retornar com o Acknowledge, nós tivemos um determinado problema. Houve algum erro de rede, alguma partição, alguma coisa que fez com que essa mensagem de conformação não fosse entregue para o nosso produtor. Então, o produtor pensando que o lote não foi entregue, ele faz o reenvio, ele faz o retry, e nesse caso, o que vai acontecer é que nós vamos ter aqui uma mensagem duplicada. Então, nós temos novamente um outro problema. Mesmo que a gente não tenha aqui o problema de falta de ordem, nós podemos causar aqui a duplicidade das mensagens. Então, existe uma outra forma que foi implementada na própria Libro do Kafka em versões... Não foram as primeiras versões, foram em versões futuras que nos ajudaram a resolver esse problema, porém veremos isso na nossa próxima aula.

---

← [Retries, MessageTimeout e MessageMaxBytes](../m04-produzindo-mensagens/f419-m04-a03-retries-messagetimeout-e-messagemaxbytes.md) · [Produtor Idempotente](../m04-produzindo-mensagens/f419-m04-a05-produtor-idempotente.md) →
