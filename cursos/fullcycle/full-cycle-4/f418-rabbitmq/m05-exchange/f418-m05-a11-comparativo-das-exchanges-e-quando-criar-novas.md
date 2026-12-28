---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 11
titulo: "Comparativo das exchanges e quando criar novas"
duracao: "06:30"
status: transcrita
conteudo_id: 15920
video_id: "a505f2ed-9667-4e2a-99e1-22c3c786f843"
temas: []
---

# Comparativo das exchanges e quando criar novas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Topic Headers - Prática](../m05-exchange/f418-m05-a10-topic-headers-pratica.md) · [Introdução a confirmação de publicação e leitura de mensagens](../m06-confiabilidade-e-persistencia/f418-m06-a01-introducao-a-confirmacao-de-publicacao-e-leitura.md) →

## Transcrição

**[00:00]** Nesta aula eu quero fazer um comparativo das exchanges e falar quando criar novas, apesar que ainda nós não temos muitas informações para poder tomar essas decisões, depois nós vamos falar mais sobre isso, mas nós já vimos todos os tipos das exchanges. Então a direct que nós vimos como primeiro tipo tem como exchange padrão o amk direct, como o Exchange padrão ou o MQ Direct, roteia de forma simples a partir da routing key exata, ela pode rotear para uma fila ou para N, se todo mundo estiver ligado com a routing key. Mas a desvantagem dela é que ela não é flexível. Se ela é muito fácil, não é flexível. Isso acaba sendo proporcional. Já a fanout, que roteia para todo mundo que está envolvido e não tem uma routing específica, ela é muito fácil de rotear.

**[00:53]** Mas como não tem filtragem, todas as filas acabam recebendo tudo. E aqui eu volto o ponto mais uma vez. Cuidado para usar fanout porque muitas empresas acabam utilizando, porque, ah, veio ali o primeiro, ah, eu quero uma coisa que roteie fácil. E aí você está desperdiçando recursos, tanto do RabbitMQ, quanto dos seus consumidores, porque eles têm que ficar descartando mensagens o tempo inteiro, e o RabbitMQ está roteando mensagens para filas que não deveriam, tá? A gente já conversou sobre isso lá na aula de fanout. Já o topic, ela é muito flexível porque ela vai usar expressão regular usando asterisco e o hash. Então você cria ali as suas routing keys e os bindings utilizando expressão regular, aí você tem uma segmentação maior.

**[01:43]** Mas dependendo de como você organiza, pode ser difícil de entender, então se você vai usar exchange do tipo topic com mq-topic, cuidado! Organize muito bem ali, já pense anteriormente quais vão ser os padrões. Eu gosto de utilizar, por exemplo, o ponto, que se torna mais fácil de ler, mas também tem que pensar quantos segmentos você quer criar. A ideia do tópico é quando você quer se inscrever num assunto. Pense se o que você vai rotear é um assunto bem amplo. Já headers é uma outra forma de fazer esse roteamento com várias segmentações, utilizando o próprio headers que nós vimos nas últimas duas aulas. Mas o que a gente tem que pensar é que dependendo de quantos headers são analisados, isso pode se tornar mais pesado na seguinte questão, que o RabbitMQ tem que fazer muitas verificações para fazer esse roteamento. Então, isso pode afetar o throughput num contexto muito amplo.

**[02:44]** Mas tudo isso tem que ser feito com monitoramento, que depois nós vamos falar sobre isso. E tem aquela outra exchange lá que não tem o nome, que é a default, e cada fila é ligada com essa exchange que você pode publicar diretamente nela. Então nós já vimos muito isso durante o curso. Mas existem outras duas exchanges, que são as outras duas que nós não vimos aqui no curso, que é a Math e a ReptMQ Trace. A Math é do tipo headers, na verdade ela é uma exchange legada, da forma que o ReptMQ trabalhava com headers, tinha um plugin, então você pode utilizar ela, mas não é recomendado. E essa ReptMQ Trace é do tipo topic, mas ela está até marcada aqui como internal true, então ela é usada para monitoramento interno do RabbitMQ.

**[03:32]** Não é recomendado que você use ela, use o próprio amq topic que está aqui. E eu quero falar também sobre quando usar exchanges existentes e quando criar novas. Essas exchanges que estão aqui elas já estão aqui para que você use por conveniência para que não seja necessário criar novas. Mas não tem problema você criar N exchanges de todos os tipos existentes. Vão ter várias situações que ainda a gente vai conversar durante o curso. Você pode, às vezes, fazer um isolamento lógico entre as aplicações. Às vezes, o Reptime Q pode ser usado com ambiente de Dev, Prod, ou vários outros ambientes, ou por domínio lógico.

**[04:22]** Às vezes, você tem áreas dentro da sua empresa que tem várias aplicações e aí você pode criar uma exchange para que seja segmentado ali as mensagens. Pode ser uma área que tenha um uso muito grande do RabbitMQ, então criar uma exchange vai ser interessante para não afetar o throughput da entrada e saída das mensagens. Isso é importante demais. Lembre-se que a Exchange é um recurso que está dentro do ReptMQ, recurso que fica recebendo as mensagens e replicando para as filas. Ele também tem a sua devida limitação, então isso pode afetar, se você usa uma Exchange para tudo, ela pode estar afetando a velocidade com com quais mensagens chegam nas filas, que vai afetar a velocidade com que os consumers consigam capturar essas mensagens. Aí tem outras políticas que podem afetar ali o quanto as exchanges podem ser criadas, tempo de vida das mensagens, dead letter exchanges, depois a gente vai falar sobre isso também.

**[05:30]** Você às vezes pode querer evitar conflitos de routing keys, controle mais granular sobre permissões de acesso, multi-tenancy e outras coisas assim pode afetar também. Se você às vezes tem aplicações multi-tenancy, então você pode querer criar exchange por tenant que você tem para poder fazer uma segmentação e não compartilhar entre os tenants. OptimQ e aí criar exchanges separadas melhora o throughput. Então, fechamos aqui o nosso arco das exchanges. É bem legal já ter esse conhecimento. Aqui a gente já tem um conhecimento básico que já dá para poder utilizar.

**[06:15]** Já conhecemos padrões, work queue e pub-sub. Qual foi o outro padrão que nós vimos? Request e reply. Conhecendo a exchange, nós já conseguimos ter esse uso básico da ferramenta.

---

← [Topic Headers - Prática](../m05-exchange/f418-m05-a10-topic-headers-pratica.md) · [Introdução a confirmação de publicação e leitura de mensagens](../m06-confiabilidade-e-persistencia/f418-m06-a01-introducao-a-confirmacao-de-publicacao-e-leitura.md) →
