---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 21
titulo: "Publicando mensagens nos Super Streams"
duracao: "14:52"
status: transcrita
conteudo_id: 16355
video_id: "0eac2a9d-43ff-4937-aac4-3d57abb9c634"
temas: []
---

# Publicando mensagens nos Super Streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Declaração do Super Streams](../m08-streams/f418-m08-a20-declaracao-do-super-streams.md) · [Consumindo mensagens nos Super Streams](../m08-streams/f418-m08-a22-consumindo-mensagens-nos-super-streams.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos fazer uma prática de publicação de mensagens com o SuperStreams. Nós já tínhamos uma classe chamada de SuperProducerBatchApplication criada na aula anterior, só para poder fazer a acessão, a declaração do SuperStream. Então nós podemos usar o restante do código, que vai ser basicamente 99% do que está aqui. Então eu vou descomentar esse código. E aí eu tenho que importar exatamente as coisas que estavam aqui antes. Então, download, o int string que não tem nada a ver com o AppChemique, apenas uma classe do Java, já havia comentado sobre isso, apenas uma feliz coincidência, e o TimeUnit.

**[00:48]** Pronto. Inclusive, deixa eu já aproveitar e fazer uma coisa aqui, porque eu tenho lá o meu SuperStream. Eu vou entrar aqui no container e fazer aqui o DeleteSuperStream que eu tinha mostrado na aula anterior. Então agora eu não tenho mais o meu SuperStream, na hora que ele executar aqui pela primeira vez ele faz a criação. Nós vamos usar com três partições que já vai criar ali em todos os nós o mesmo número de partições. Ótimo. E aqui eu vou mudar o nome do stream que é teste super stream, mas o método não pode ser stream mais, tem o super stream.

**[01:33]** Ok. O restante é a mesma coisa. Então, vamos rodar a nossa classe. Ele deu um erro ali, mas vamos verificar se ele vai criar aqui o stream. O stream está aqui criado, mas vamos voltar aqui para o erro. Ele está falando que uma configuração de roteamento precisa ser especificada quando um super stream está setado ou configurado. E é o que é necessário de um publicador fazer como nós vimos, vamos refrescar aqui a memória. Eu tenho que passar uma routing key na hora de publicar, seja o que eu estou fazendo com a ID da empresa ou seja qualquer outra informação.

**[02:25]** Quando a exchange do SuperStream é criada, eu tenho que passar ou a routing key, pode ser ABC, ou usar o valor que está no XStreamPartitionOrder. São essas duas informações para ele poder saber para onde ele vai rotear diante das réplicas, das partições existentes. E aí que vem o problema, como que eu vou fazer essa definição? Poxa, eu só quero publicar a minha mensagem. Aí depende da biblioteca que você tem para ela poder te ajudar a fazer esse roteamento. No caso das libs mantidas pela equipe do Raptime Queue, nós temos uma facilidade. Ela já vai nos ajudar bastante. Ela entrega uma função chamada de routing, que nós recebemos a mensagem.

**[03:19]** E dá para definir aqui qual vai ser o dado que ele vai usar como referência para poder fazer o cálculo. Então a lib vai fazer um cálculo do roteamento já nos ajudando. Eu só tenho que definir aqui um valor que seja aleatório para ajudar a lib a fazer o cálculo de gerar esse routing key que por enquanto nós vamos nos concentrar nesse 0, 1 e 2. Então qualquer valor que eu retornar aqui depois na hora de definir a routing key ela vai fazer exatamente assim routing key vai ser igual, ela vai aplicar um algoritmo chamado de Moomoo Hash, passando o valor, que é o retorno ali, que nós fizemos, resto da divisão, número de partições ou réplicas.

**[04:26]** No caso vai ser 3, porque quando eu me conecto, eu consigo pegar essa informação. Então aqui vai ser sempre 0, 1 ou 2. Então colocando um valor aleatório ajuda a sempre que a gente tenha esses valores sendo gerados de forma mais aleatória possível para que nós possamos fazer essa divisão. Poxa, eu quero publicar essas 100 mensagens ou a cada publicação que eu quero fazer, eu quero a escolha de um número específico para ajudar nesse balanceamento. Esse algoritmo aqui é um algoritmo bem utilizado, ele aqui é um algoritmo bem utilizado, ele não é um algoritmo criptográfico, é só para poder fazer o hash, você passa um valor ali para ele e ele acaba gerando um número para você, tende a ter uma chance bem pequena de colisões quando você passa aqui determinados valores, a chance de gerar aqui um hash igual é muito pequena.

**[05:32]** Enfim, a gente não quer que algo também dificulte esse processamento, tem que ser algo muito rápido. É muito comum que nós usemos o id da mensagem como referência para muitas coisas. Até o momento eu não lembro se a gente definiu, mas para uma publicação convencional, seja em stream, em filas convencionais, nós podemos criar um ID para a mensagem, pode ser um UID, pode ser qualquer coisa, que serve até depois para poder fazer alguma identificação dela. Então nós podemos pegar aqui a mensagem, getProperties, getMessageIdAsString.

**[06:21]** Pronto. Aí aqui tem que ser um MessageBuilder, esse... o que ele está achando aqui comigo? No caso, o MessageBuilder não, o ProducerBuilder, que é o Message aqui embaixo. Aí nós podemos adicionar aqui o ID da mensagem, adicionamos nas propriedades da mensagem, que ela tem propriedades também, aí tem aqui o messageId, pode ser um número, pode ser qualquer coisa. Aí eu posso pegar aqui a classe de UID do Java com o handleUID, ele vai gerar aqui um UID versão 4. Já está ótimo. Aí aqui sim é o messageBuilder, que eu estava querendo colocar ali em cima.

**[07:08]** Pronto. Então, esse valor aqui vai ser capturado e retornado como base para ele poder fazer esse algoritmo já nos ajudando. Então, na verdade, eu posso até melhorar isso aqui. já nos ajudando. Então, na verdade eu posso até melhorar isso aqui. Para os didáticos, vamos fazer o return para a informação em System.out.println porque aí nós podemos ver exatamente o valor do que está sendo publicado. Aqui ele já salvou um milhão de vezes. Vamos fazer o seguinte, vou voltar para cá, vou excluir o meu super stream vou rodá-lo vou dar publicação, ele vai criado do zero ali, vamos ver como que vai estar a distribuição das mensagens, então, na verdade já foi bem rápido, ele publicou tudo certinho, não deu nenhum erro vamos aqui em queue in Streams.

**[08:06]** Está vendo? Ele fez aqui a sua distribuição. Não vai ser idêntico, mas é uma forma de fazer o balanceamento. Então, pensando aqui que eu tenho um UID como esse. Então ele vai lá, clica o algoritmo, isso aqui gera um inteiro, do inteiro se divide pelo número de partições. Pronto, então ele está gerando aí o 0 ou 2 e publica. Então isso aqui é muito legal. Agora, se eu quiser fazer... isso aqui já é algo que nós estamos fazendo a definição, que é necessário, mas se eu quiser ainda ter mais controle sobre isso, eu posso. Vamos fazer aqui um outro exemplo de usar binding key.

**[09:22]** Aí fazendo aqui dessa forma... Vamos aumentar essa parte, fazer um novo routing, e aí nós podemos passar. A única questão é definir como que a gente pode criar algo desse tipo aqui, poderia ser um resto da divisão. Então vamos colocar aqui um int number vai ser igual a um message.

**[10:15]** Dá para poder pegar, que é algo bem aleatório, a gente pode pegar justamente o id da mensagem, messageIdAsString, com o hashCode. Esse hashCode é algo do próprio Java, qualquer string que você tem, ele te gera um número aleatório também, ele acaba fazendo isso rápido e com a chance muito pequena de colisão. Então, eu poderia colocar aqui algo desse tipo assim. REST vai ser exatamente o número, o resto da divisão por 3. Aí, se REST for igual a 0, vai ser aqui 1, caso contrário, aqui 2, caso contrário, aqui 3.

**[11:11]** O código do próprio Java. Aí nesse caso aqui, para que ele respeite esse valor que eu estou colocando, então eu posso passar aqui a key exatamente para que eu estou falando para ele assim, olha, eu quero usar exatamente a informação da key como referência, né, e não esse argumento aqui da ordem. ordem. Então, vamos... na verdade ele já publicou, né, que eu estou salv a mensagem dessa forma que está aqui?

**[12:15]** Ele vai conseguir fazer? Vamos excluir o stream. Só por precaução para o producer e verificar se ele está todo zerado. Não tem nada. Ok, então vamos publicar. Publicou as mensagens e vamos olhar como que ficou. Então ele tem a distribuição aqui e é justamente o que está acontecendo, mesmo que eu tenha a routing key que agora não corresponde ali aos números incrementais, quando ele está usando incrementais, quando ele está usando a routing sem aquele key, ele vai pegar esse número, aí ele vai fazer o código, ele vai fazer esse algoritmo aqui com o order, justamente para ele poder mandar. Então você consegue esse comportamento em qualquer das bibliotecas, mas claro, aí depende da maturidade da biblioteca.

**[13:30]** Dentro das libs da equipe do RaptureMQ, nós já temos esse comportamento. Eu não testei todas as libs, mas eu acredito que, pelo menos, a de .NET, pelo que eu me lembro, tem isso aqui. Mas a questão é justamente garantir essa... Às vezes eu posso querer diluir entre as partições ou as réplicas, ou eu posso querer definir pela minha lógica aqui, baseado na mensagem, não, para onde que ela vai. Justamente para que a gente tenha aquela situação de ordenação, garantir a ordem de processamento, porque se todas as mensagens de um determinado contexto vêm para uma réplica só, elas vão ser processadas pelo consumidor na ordem que elas foram publicadas.

**[14:21]** Isso aqui é justamente uma cópia do Kafka, né? Esse SuperStreams é justamente uma implementação do Kafka, mas de um pouco diferente, né? Não quero comentar aqui, mas se você quiser dar uma olhada no Kafka depois, você vai ver que o Kafka tem os fundamentos parecidos, mas a implementação lá é chamada de tópico, aí tem as partições também, mas enfim. Então, conseguimos publicar e vimos aqui como fazer a diluição entendendo esse roteamento das mensagens.

---

← [Declaração do Super Streams](../m08-streams/f418-m08-a20-declaracao-do-super-streams.md) · [Consumindo mensagens nos Super Streams](../m08-streams/f418-m08-a22-consumindo-mensagens-nos-super-streams.md) →
