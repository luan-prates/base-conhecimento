---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Consumindo mensagens"
aula: 5
titulo: "Auto Offset Reset"
duracao: "04:27"
status: transcrita
conteudo_id: 17361
video_id: "665dc0e7-5755-4dd2-a86c-4098bb114e3c"
temas: []
---

# Auto Offset Reset

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Consumindo mensagens](f419-m05-consumindo-mensagens.md)

← [Store Offset](../m05-consumindo-mensagens/f419-m05-a04-store-offset.md) · [Deserializers](../m05-consumindo-mensagens/f419-m05-a06-deserializers.md) →

## Transcrição

**[00:00]** Pessoal, nessa aula nós falaremos sobre a propriedade Auto Offset Reset do consumidor. Para isso eu vou colocar aqui um novo produtor para ser executado. Ele está produzindo um tópico que não existe, portanto o tópico será criado. Observe que nós produzimos aqui a partir do offset 0, beleza? Agora nós vamos colocar também um consumidor para ser executado. Esse grupo aqui é um grupo novo. Nós nunca subimos nenhum consumidor que pertencesse a esse grupo. E nós vamos verificar aqui o que acontece quando esse consumidor começar a rodar. Bom, nós começamos aqui a processar a partir do offset 39. Ou seja, todas as mensagens que elas foram produzidas anteriormente, elas são ignoradas. Quando nós temos esse cenário de subirmos um consumidor novo, um grupo novo, nós vamos processar a partir da próxima mensagem produzida a partir do momento em que nós colocamos o consumidor para rodar, certo? Então, lembre-se disso. Todas as mensagens anteriores são ignoradas por padrão. Você pode, claro, alterar esse comportamento. Então, nós podemos vir aqui e colocar auto offset reset como sendo igual a earliest. Dessa forma, quando nós começarmos a processar, nós vamos obter a primeira mensagem disponível, o primeiro offset disponível. A opção padrão era latest. Então, se for isso que você deseja, você nem precisa definir, tá? Mas vamos verificar aqui o que acontece com earliest. Para esse exemplo, nós precisamos agora, claro, alterar aqui para um novo grupo ID, para um novo consumer group.

**[01:31]** Então, vamos colocar aqui para executar. O nosso produtor ainda está executando. E observe que todas as mensagens anteriores agora foram processadas, porque nós começamos a partir do offset zero. Então, essas daqui são as duas opções... Essas, melhor dizendo, são as duas opções mais comuns de serem utilizadas. Preste bastante atenção quando utilizar esse EARLISH, porque o seu tópico pode ter milhões de mensagens, mas existe também uma terceira opção. que é a opção Error. Deixa eu parar aqui a execução do meu consumidor. Beleza? Nós podemos aqui, então, especificar erro, que é o seguinte. Imagina que você tenha processado várias mensagens, você tenha feito os commits e tenha parado a execução do seu consumidor. Então, o Kafka vai ter salvo lá no broker quais foram, melhor dizendo, os últimos offsets processados para esse grupo específico, ou quais são os próximos offsets que devem ser processados. Mas o que acontece, por exemplo... Eu vou parar aqui o meu produtor. O que acontece se eu excluir as mensagens desse tópico?

**[02:38]** Por algum motivo as mensagens foram excluídas, tá? Então, vou excluir aqui as mensagens. Observe o seguinte, que nós temos aqui esses consumidores, eu vou pegar aqui esse grupo 2, e nós podemos observar que o Kafka salvou aqui para esse grupo 2, que na partição zero, a próxima mensagem que nós precisamos ver é a mensagem de offset 222. Mas, como nós excluímos as mensagens, nós não temos esse offset disponível. Então, quando nós colocamos erro e nós temos justamente esse cenário de não ter um offset disponível, você já supõe que nós vamos ter uma exceção. Então, eu vou colocar aqui o consumidor para executar novamente e nós temos aqui um erro. O fetch das mensagens falhou porque o offset não estava disponível no broker.

**[03:23]** Agora, nós podemos alterar isso também, colocando aqui qualquer uma das outras duas opções. Então, as duas opções aqui de Latest e Earliest não lançam nenhuma exceção. E aí vai depender do que nós queremos, tá? Nós podemos colocar aqui, por exemplo, Latest, beleza? Colocar aqui para executar novamente o nosso consumidor. Então, ele mostra aqui uma mensagem de warning, falando que nós tivemos aqui um offset reset, o offset aqui era o 222, agora ele foi para o final das mensagens, tá? Ele posicionou ali o offset lá no final da minha partição. Então, se nós colocarmos o producer aqui para rodar de novo, colocando o producer, beleza, mensagens sendo produzidas, e o consumidor voltou aqui a processar as mensagens a partir do offset 287. Certo? Então, mais uma propriedade, mais uma configuração importante para nós nos atentarmos quando criarmos os nossos consumidores.

---

← [Store Offset](../m05-consumindo-mensagens/f419-m05-a04-store-offset.md) · [Deserializers](../m05-consumindo-mensagens/f419-m05-a06-deserializers.md) →
