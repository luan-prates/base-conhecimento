---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 8
titulo: "Partições distribuídas"
duracao: "05:41"
status: transcrita
conteudo_id: 7188
video_id: "b325cca4-3ea0-4d09-9515-8c2588ef6ae5"
temas: []
---

# Partições distribuídas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Garantido ordem de entrega](../m01-introducao/f327-m01-a07-garantido-ordem-de-entrega.md) · [Partition leadership](../m01-introducao/f327-m01-a09-partition-leadership.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Eu acho que agora está começando a ficar um pouco mais claro toda essa história de partições das KISS, dos tópicos aí pra você. Mas o que acontece? Existe muito por trás, vamos dizer, do Kafka, de como que ele funciona, principalmente em relação a essa distribuição das partições. E agora a gente vai entender um pouco melhor sobre como tudo isso aí funciona. Então vamos falar um pouquinho aqui sobre partições distribuídas. Vamos lá, eu tenho um tópico aqui, tópico de vendas, legal, e eu tenho o broker A com a partição 1. Aí o que acontece? Eu tenho o broker B com a partição 2. Eu tenho o broker C com a partição 3.

**[00:46]** Então o que acontece? Cada vez que eu mando uma mensagem, uma hora cai em cada broker. Então perceba, cada broker é uma máquina totalmente diferente, mas essas partições, elas ficam separadas. A partição é basicamente um local indígena onde ele vai guardar as mensagens. Tem os segmentos das mensagens e elas ficam guardadas ali. Então o que vai acontecer aqui nesse nosso ponto? Assim acontece, vamos lá. Agora vamos imaginar o seguinte, vamos imaginar que eu tenho agora essa situação aqui. Eu vou escolher algo que a gente chama de Replicator Factor. Nesse caso eu estou falando que o Replicator Factor é igual a 2. Wesley, do que você está falando? Olha só que interessante. Agora eu tenho o broker A com a partição 1 e 3.

**[01:44]** Agora eu tenho o broker B com a partição 2 e 1. E agora eu tenho o broker C com a partição 3 e 2. Wesley, que loucura é essa? Espera um pouquinho, deixa eu pensar. Olha só que interessante, galera. Da forma anterior como estava, estava tudo ok, a gente tinha a escala de distribuição, mas o problema era, se um broker caísse, a gente ia perder os dados de uma partição. As mensagens iam ser perdidas e lembra, a gente tem que garantir resiliência. Então por conta disso, no Kafka, a gente pode escolher algo que a gente chama de Replicator Factor. O que isso acontece no final das contas? Quando eu crio um tópico, eu falo, esse tópico vai ter três partições com Replicator Factor de... Replication Factor, na realidade. Com um Replication Factor de 2.

**[02:35]** Então eu estou dizendo o seguinte, olha, você teve três partições, porém, essas partições, elas têm que ter pelo menos duas cópias em cada broker, legal? Então o que vai acontecer aí no final das contas é que, se um broker cair, eu garanto que eu tenho um backup daquela partição que foi embora com aquele broker, legal? Então o Replication Factor aqui, ele vai nos ajudar demais em relação a garantir resiliência. Por quê? Porque as partições, elas ficam distribuídas, mas também a gente consegue colocar cópia. Mas olha só que interessante, já pensou se eu falo o seguinte, olha, eu vou criar um tópico e esse tópico vai ter, por exemplo, 10 partições. Mas os meus dados são tão importantes que eu não posso nem pensar em perder. Então eu quero um Replication Factor, por exemplo, de 4.

**[03:30]** Então o que significa? Que eu vou ter 10 partições, legal? Mas, nos brokers que eu tiver, eu vou ter que ter quatro cópias dessas partições separadas ali pra mim. Então a grande sacada é, morreu um broker, não perdi nada, morreu outro broker, não perdi nada, morreu outro broker, não perdi nada, morreu outro, aí você perdeu, entende? Então de acordo com o quão mais crítico é a sua aplicação, maior você pode aumentar o Replication Factor. O grande ponto é que quanto maior o Replication Factor, mais espaço em disco você vai ter, mais vai consumir do seu broker e tudo mais. Então você tem que ser mais wise, sábio, em conseguir normalmente entender o quanto você vai colocar. Normalmente, as pessoas que eu conheço que estão ali na linha de batalha com Kafka, normalmente utilizam dois ou três. Três quando é algo muito crítico, mas o dois é o mínimo que você tem que fazer, você tem que manter a parada funcionando.

**[04:41]** Vai depender muito do seu cluster, mas a grande sacada é que se você conseguir garantir a replicação, não tem perigo se um broker ficar down, porque o Kafka vai ter a cópia daquela mensagem em outro broker ali pra gente, legal? Então isso aí é extremamente importante para você entender, porque você já começa a pensar na genialidade em toda essa arquitetura do Kafka. Agora eu tenho partições distribuídas, eu consigo fazer mais pessoas lerem, mas para diminuir o risco desses brokers caírem e as mensagens perderem, eu consigo criar cópias dessas mensagens distribuídas em outros brokers, para que eu garanta mais resiliência e mesmo assim eu consigo escalar, mesmo assim eu consigo garantir resiliência, consigo garantir alta disponibilidade das minhas informações. Top demais como o Kafka foi feito, realmente eu fico apaixonado toda vez que eu falo sobre isso, porque eu acho uma solução realmente genial.

---

← [Garantido ordem de entrega](../m01-introducao/f327-m01-a07-garantido-ordem-de-entrega.md) · [Partition leadership](../m01-introducao/f327-m01-a09-partition-leadership.md) →
