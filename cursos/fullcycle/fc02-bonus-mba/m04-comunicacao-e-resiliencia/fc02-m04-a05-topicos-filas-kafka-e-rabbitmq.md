---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 5
titulo: "Tópicos, Filas, Kafka e RabbitMQ"
duracao: "08:09"
status: transcrita
conteudo_id: 15396
video_id: "29564372-5cf7-4cd0-bbe8-712a5b5187d7"
temas: []
---

# Tópicos, Filas, Kafka e RabbitMQ

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [REST, gRPC e GraphQL](../m04-comunicacao-e-resiliencia/fc02-m04-a04-rest-grpc-e-graphql.md) · [Websockets vs SSE](../m04-comunicacao-e-resiliencia/fc02-m04-a06-websockets-vs-sse.md) →

## Resumo da plataforma

### Persistência temporária da mensagem
Em comunicação assíncrona, a mensagem precisa permanecer armazenada por algum tempo para que o consumidor não precise estar disponível no mesmo instante do envio. Essa persistência temporária é a base operacional do enfileiramento já discutido antes: a intenção da operação é registrada e pode ser processada depois. O ponto novo aqui não é apenas “ter uma mensagem”, mas definir onde ela fica, por quanto tempo fica acessível e como será entregue aos consumidores.

### Tópico como canal de difusão
Tópico é um canal no qual mensagens de um mesmo contexto são publicadas para que múltiplos interessados possam observá-las. Ele organiza a difusão da informação por assunto, em vez de direcioná-la imediatamente a um único processador. Retomando o cenário de compra aprovada, o tópico concentra esse fato para que estoque, nota fiscal e entrega consumam a mesma ocorrência sem depender uns dos outros.

### Publish/Subscribe
Publish/Subscribe é o modelo em que um produtor publica uma mensagem e um conjunto de subscribers decide recebê-la com base no tópico assinado. A característica central desse modelo é a relação 1 para N: uma única publicação pode gerar cópias lógicas para vários consumidores independentes. Isso é útil quando o mesmo fato de negócio precisa acionar reações paralelas em serviços diferentes, sem acoplá-los diretamente ao produtor.

### Kafka como ferramenta orientada a tópicos
Apache Kafka materializa esse modelo com foco em tópicos observados por grupos de consumidores. O produtor publica no tópico, e os consumidores ficam ouvindo esse canal para obter a informação quando ela chega. Nesse desenho, o centro da arquitetura é a difusão do evento por assunto, não o roteamento detalhado por fila individual.

### Filas como processamento direcionado
Fila é uma estrutura de armazenamento temporário voltada a entregar a mensagem para processamento em um fluxo mais direcionado. Embora também retenha mensagens até o consumo, sua semântica operacional enfatiza quem vai processar cada item, e não quantos interessados podem observar o mesmo fato. Isso a torna adequada quando a preocupação principal é distribuir trabalho para consumidores específicos.

### Exchange e roteamento de mensagens
Exchange é um hub de roteamento que recebe a mensagem publicada e decide para quais filas ela será encaminhada. Essa decisão ocorre com base em regras associadas à própria exchange e, em muitos cenários, em dados presentes na mensagem. O ganho arquitetural está em separar quem produz da lógica de distribuição, permitindo alterar destinos e critérios de roteamento sem mudar o produtor.

### RabbitMQ como ferramenta orientada a exchange e filas
RabbitMQ organiza a comunicação em torno da combinação entre exchange e filas. O produtor não envia diretamente para o consumidor final; ele envia para a exchange, que encaminha a mensagem para uma ou mais filas conforme as regras configuradas. O núcleo do modelo, portanto, não é um canal de difusão por tópico, mas um mecanismo explícito de roteamento para destinos de processamento.

### Remoção da mensagem após leitura
No fluxo descrito para filas, a mensagem é removida da fila depois que um consumidor a lê. Essa semântica contrasta com o modelo orientado a tópico apresentado antes, no qual vários consumidores podem obter a mesma mensagem a partir do mesmo canal. A consequência prática é que a fila representa trabalho pendente a ser retirado do buffer, enquanto o tópico representa informação publicada para múltiplos interessados.

### Escolha da ferramenta pelo contexto
Kafka, RabbitMQ, ActiveMQ, Amazon SQS, SNS e Google PubSub resolvem comunicação assíncrona, mas não da mesma maneira operacional. A escolha depende do contexto da empresa, do orçamento, da capacidade operacional da equipe e do tipo de fluxo que precisa ser implementado: difusão para muitos interessados, roteamento por regras ou processamento direcionado. Ferramenta de mensageria não é decisão de preferência; é decisão arquitetural condicionada pelos trade-offs do cenário.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente falou um pouco aí sobre, de forma assíncrona, protocolos e coisas desse tipo, vamos aqui falar sobre assincronismo, mas no contexto aqui de ferramentas, protocolos e tudo mais. Então, o que acontece? Quando a gente está falando em comunicação, protocolos e ferramentas, a gente começa a entrar numa seara bem complexa, porque nesses tipos de casos nós temos muitas ferramentas e formas de trabalhar. Mas, de forma geral, quando a gente está falando de trabalhar com assincronismo, normalmente a gente vai escutar dois termos, alguns termos muito claros.

**[00:48]** Um termo são filas e outros são filas e tópicos. Filas e tópicos. Normalmente esses aí são caras que normalmente a gente costuma escutar. Bom, primeiramente o que eu quero trazer aqui pra vocês. Quando a gente tá falando tanto em assincronismo, a gente pensa que, para que eu consiga receber uma mensagem e que a pessoa que tá interessada naquela mensagem não esteja no ar naquele momento, essa mensagem ela precisa ficar em algum lugar. Então, ela fica numa fila. Ou seja, existem ferramentas específicas para que elas fiquem armazenando essas mensagens e para que essas mensagens sejam consumidas em algum momento. E para isso, existem diversas ferramentas e formas de você conseguir trabalhar.

**[01:39]** Então, o que acontece? A gente tem alguns formatos para a gente conseguir trabalhar. Um formato muito claro é o formato PubSub, legal? O que que é o formato PubSub? Published Subscriber. Isso significa o quê? Eu tenho um produtor da mensagem, legal? Que vai enviar essa mensagem pra, em algum lugar, em algum, para alguma ferramenta, legal? E eu tenho o subscriber. O que é esse cara? É o cara que é interessado naquela mensagem. Agora, a grande sacada de quando a gente está falando de PubSub é que eu posso ter mais de um, tá? Eu posso ter diversos subscribers interessados naquela mesma mensagem.

**[02:29]** O que significa? Significa que vamos imaginar que toda vez que aconteceu uma compra, aí uma compra foi aprovada, a área de estoque tem que ser avisada, a área de nota fiscal tem que ser avisada, a área de envios tem que ser avisada. O que pode acontecer nesse momento, então? O produtor manda uma mensagem em um determinado tópico, ou seja, um local onde aquele tipo de contexto, daquele tipo de mensagem vai ficar armazenada. E aí as pessoas, os consumidores, as pessoas não, os consumidores, quem tem interesse, então vamos imaginar que eu tenho um microserviço de estoque, um microserviço de entrega, um microserviço de nota fiscal, eles ficam ao mesmo tempo escutando aquele tópico.

**[03:15]** Quando chega uma mensagem, cada um pega uma cópia dessa mensagem. Então, o que isso faz é com que interessados consigam ver essas mensagens e o mais interessante é que isso acaba sendo de 1 para muitos, né? Ou seja, isso aqui acaba sendo de 1 para N. Ou seja, eu posso ter N pessoas querendo ver esse tipo de mensagem, tá? Então, esse aí é um padrão muito conhecido e tem diversas ferramentas que trabalham com esse tipo de padrão, tá? Então, esse aí é um padrão muito conhecido e tem diversas ferramentas que trabalham com esse tipo de padrão, tá? Então, é bem interessante como esse tipo de coisa funciona. Caras que trabalham bastante nesse padrão, tá? Com PubSub, né? Apache Kafka tem tópicos, certo?

**[04:03]** Onde grupos de consumidores ficam ouvindo o tópico para pegar a informação. Legal? Caras muito comuns que fazem isso, o Redis também, né? Até o Postgres. Ele tem recursos aí de PubSub e etc. Apesar de eu não ver muita gente utilizando, não. Mas a gente tem diversas caras que utilizam normalmente esses tipos de padrão. Legal? Por outro lado, a gente tem outras ferramentas que utilizam outros protocolos que trabalham de formas ligeiramente diferentes. Por exemplo, eu posso trabalhar com um padrão aqui nesse caso de filas, legal? E essas filas, toda vez que eu mando uma mensagem, eu mando essa mensagem para uma exchange, que é um hub de roteamento de mensagens.

**[05:07]** Legal? Então, o que isso acontece no final das contas? Eu mando uma mensagem, essa mensagem vai para uma exchange e de acordo com as regras do dado que tem na mensagem e da exchange, essas mensagens são enviadas para filas diferentes. E o que são filas? São locais onde as mensagens elas são enviadas para filas diferentes. E o que que são filas? São locais onde as mensagens são armazenadas. Elas são ali super similares aos tópicos, tá? Agora, a grande diferença aqui, quando a gente tá falando nesse caso, é que eu tenho roteadores que ficam encaminhando essas mensagens de acordo com algumas regras, tá? Mensagens. Mensagem, mensagem, ele vai enviar essa mensagem, essa mensagem vai cair numa exchange, ela vai cair numa exchange, essa exchange vai pegar essa mensagem e encaminhar essa mensagem para onde?

**[06:23]** Para duas filas, por exemplo, aqui. E aqui eu posso ter um consumidor, um outro programa, que vai ler essa mensagem dessa fila. E quando a mensagem dessa fila é lida, essa mensagem é apagada aqui dessa fila. Legal? Então, esse é um formato que é bem interessante, né? E uma das ferramentas mais comuns que a gente acaba vendo no mercado para isso, tá? Que é muito comum, é o RabbitMQ, tá? Tanto Apache Kafka, RabbitMQ, Amazon, SQS, SNS, etc., são todas ferramentas que nos possibilitam, de uma forma ou de outra, trabalhar de forma assíncrona.

**[07:15]** Eu acho que é esse que é o grande ponto. Qual você vai utilizar vai depender do contexto, vai depender do dinheiro que a empresa tem, do contexto que a empresa está, dos profissionais que trabalham na empresa, porque eles têm que dominar essas ferramentas também, então tem muita coisa por trás na hora de você escolher e aí durante a semana a gente vai debater sobre esses tipos de coisa, tá? Mas é importante você conseguir entender todo esse tipo de coisa, legal? Então a gente tem diversas ferramentas, tá? Então, a gente tem Apache Kafka, a gente tem RabbitMQ, ActiveMQ, Amazon SQS, SNS, Google PubSub. Assim, tem muita opção no mercado para a gente conseguir trabalhar. O importante é você saber que esses caras acabam existindo. Beleza?

**[08:01]** Agora, próximo vídeo, a gente vai falar de outros dois caras que são

---

← [REST, gRPC e GraphQL](../m04-comunicacao-e-resiliencia/fc02-m04-a04-rest-grpc-e-graphql.md) · [Websockets vs SSE](../m04-comunicacao-e-resiliencia/fc02-m04-a06-websockets-vs-sse.md) →
