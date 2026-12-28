---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 3
titulo: "Trabalhando com múltiplos consumidores"
duracao: "07:24"
status: transcrita
conteudo_id: 15886
video_id: "ffb9ee35-5bc0-45df-82e5-2c5eb3f69059"
temas: []
---

# Trabalhando com múltiplos consumidores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Asserção de filas](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a02-assercao-de-filas.md) · [Confirmação de entrega das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a04-confirmacao-de-entrega-das-mensagens.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos rodar um laboratório para ver que é possível ter múltiplos consumidores conectados em uma fila. E obviamente quanto mais consumidores eu tenho um aumento do throughput, ou seja, das mensagens que são processadas por segundo. Eu consigo processar muito mais mensagens. Então nesse exemplo de múltiplos consumidores 04, mais uma vez com producer e consumer, agora o producer vai determinar 10 mil mensagens no array do JavaScript. Essa aqui é a forma de determinar essas mensagens. E com o promise all, até de forma absurda, será publicado instantaneamente essas 10 mil mensagens.

**[00:57]** Esse promise all pegando esse array, ele vai fazer 10 mil publicações de forma independente, mas de forma paralela. O arquivo de consumer não muda, é o mesmo que foi utilizado na aula anterior em que nós falamos ali dos formatos das mensagens. Então nós vamos fazer aqui o seguinte laboratório. Primeiro eu vou deixar o consumidor 1 rodando. Aqui ele estava consumindo mensagens que estavam já presentes na fila. Eu vou rodar novamente apenas para não ter nenhuma nova mensagem e vou executar o segundo consumidor. Então a execução do consumidor é apenas executar novas instâncias. Vamos checar aqui executar novas instâncias.

**[01:52]** Vamos checar aqui a fila, que ela terá dois consumidores. Cada consumidor terá uma atribuição no canal com uma identificação diferente e várias informações. Eles estão conectados a essa fila de produtos. Agora nós vamos publicar as mensagens e veremos os logs para ver se os dois consumidores estão consumindo essas mensagens. Então aqui eu vou trocar para producer e deixa ele fazendo a publicação. Na verdade eu até fiz errado aqui. Eu peguei da aula anterior, tem que ser a 04. Então aqui o consumer e aqui também o consumer.

**[02:51]** Eu vi que ele tinha publicado apenas a mensagem uma só, não era esse o resultado esperado. Pronto, ele enviou aqui as mensagens. Então olha só que ele recebeu aqui muitas mensagens, são muitos logs, não vai ser mostrado, e aqui também nós recebemos muitas mensagens. Vamos comparar alguns IDs para ver se tem diferença. Está vendo que está espaçado? 90, 92, aí o outro 91, 93. Cada consumidor vai receber mensagens diferentes.

**[03:38]** Então, quando o ReptMQ vê que tem vários consumidores, ele vai distribuir essas mensagens entre os consumidores. Não há uma regra necessariamente para essa distribuição, mas existe uma configuração chamada de prefet, que ele vai enviar uma leva por padrão de mensagens para esse consumidor. Então o consumidor já fica com o buffer dessas mensagens, ele vai processando, depois é enviado novas mensagens. Nós vamos discutir sobre essa distribuição depois. Então cada consumidor vai fazendo o consumo. Se eu tivesse apenas um consumidor, ele iria demorar um pouco mais do que ter dois. Vamos pensar a princípio que 5 mil mensagens foram enviadas para um consumidor E 5 mil mensagens foram enviadas para outro Então tem o paralelismo nessa execução Ele também não tem nenhuma priorização para poder mandar para os consumidores Você pode determinar um valor de um buffer de mensagens que é enviado para esses consumidores. Então, o WebTune aqui vai lá e envia um bloco de 500 ou qualquer outro valor que é determinado.

**[04:50]** Aqui não tem esse prefet, ele está como zero, então não há limitação das mensagens enviadas para os consumidores. Está vendo aqui o prefet como zero. Então, ele vai enviando conforme vai recebendo. Dependendo do número de consumidores e do volume de mensagens, se você está recebendo poucas mensagens, às vezes somente um consumidor está consumindo e os seus outros estão ociosos. Então é necessário verificar o throughput que você deseja, baseado no volume de mensagens, e fazer um monitoramento contínuo também para que essa comunicação seja eficiente. O que acontece também é que o RabbitMQ vai se comunicar sempre com esses consumidores para saber se eles estão de pé.

**[05:40]** Nós temos algo chamado de Heartbeat. Nós podemos colocar assim. Heartbeat, que é justamente o batido do coração. O ReptMQ precisa ter um sinal de vez em quando dos consumidores para saber se ele está vivo, porque senão ele vai considerar que o consumidor morreu, caso então teria um consumidor, se eu tivesse três eu teria dois, porque um não está mandando o sinal. Esse heartbeat é um sinalzinho que não onera, nem o RAPTMQ nem o consumidor, por essa, na verdade, a troca dos dois, tanto que o ReptMQ como um server está funcionando e o consumidor também está funcionando, mas nós podemos ter quantos consumidores forem necessários para uma fila, cada um recebe as suas mensagens e elas vão sendo removidas. Veja que eu não tenho mais nenhuma mensagem aqui em produtos.

**[06:54]** Pode acontecer cenários muito raros de às vezes os dois consumidores receberem a mesma mensagem. A questão é que nós temos garantia de entrega pela mesma vez, mas pode acontecer. E aí nós temos que trabalhar mais uma vez. Lembra do que eu falei que vai aparecer muito aqui no curso, da idpotência. Porque se eu receber mensagens duplicadas nos dois consumidores, eu tenho que garantir que eu não duplique esse processamento. Que eu vou fazer alguma coisa em relação a saldo, alguma coisa assim, que eu vou enviar um e-mail, não envio dois e-mails para a pessoa.

---

← [Asserção de filas](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a02-assercao-de-filas.md) · [Confirmação de entrega das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a04-confirmacao-de-entrega-das-mensagens.md) →
