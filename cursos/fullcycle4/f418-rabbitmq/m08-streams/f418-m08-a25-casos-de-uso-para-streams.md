---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 25
titulo: "Casos de uso para streams"
duracao: "05:00"
status: transcrita
conteudo_id: 16358
video_id: "57339dee-25a9-44f1-9554-a95ab39611a6"
temas: []
---

# Casos de uso para streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Reprocessamentos com streams](../m08-streams/f418-m08-a24-reprocessamentos-com-streams.md) · [Introdução aos plugins](../m09-plugins/f418-m09-a01-introducao-aos-plugins.md) →

## Transcrição

**[00:00]** Nesta aula eu quero discutir exatamente casos de uso para streams, apesar que nós já falamos muito disso ao longo das aulas que nós tivemos nesse capítulo, então algumas coisas já ficam implícitas, mas eu quero deixar uma aula reservada para isso. Nós sabemos que streams armazenam os dados por um tempo, até um tempo longo, dependendo do que é necessário, e tem uma grande performance. Isso difere das filas tradicionais. Então, logo nisso, nós já podemos pensar. de processar milhões de mensagens por segundo. Porque strings podem ter a vazão de 100 mil até 1 milhão de mensagens.

**[01:17]** Algo que a gente vai ter que ter uma grande infraestrutura com o WebTMQ usando o quorum para chegar num número desse. Então, se você precisa de um throughput muito grande, streams são recomendados. Tem o caso que dificilmente sua fila vai chegar perto do estado vazio. Por ter essa publicação de milhões de mensagens, se você tem uma fila core, a ideia é esvaziar a fila como nós já dissemos. Se as mensagens não são processadas rapidamente, vai enchendo, vai enchendo, vai enchendo e a ideia não é essa. Então se você tem esse cenário, streams também são recomendados.

**[02:05]** E claro, eu tenho essas milhões de mensagens, eu tenho muitas mensagens sendo armazenadas lá, se você precisa fazer replay de processamento, seja para recontagens, auditorias, auditorias Streams são muito bons, porque imagina, se você tem aí uma política de retenção até de meses, você pode reprocessar tudo dessas informações algo que é muito complicado lidar com as filas tradicionais, porque a ideia é justamente convergir esse estado vazio consumiu a mensagem ela sai da fila, então nós podemos fazer essas recontagens escrevi errado, auditoria podemos fazer uma viagem no tempo de várias formas.

**[03:07]** E nós vimos lá que é possível fazer o posicionamento de offset através de timestamp. Então, é muito legal esse tipo de comportamento aqui. Lembre-se que tem aquela possibilidade de falhar streams, ele tem a preocupação com consistência, mas por ele não usar o fsync diretamente, há uma chance de perdermos as informações, que é muito remota, mas ela acontece. acontece. Então, em muitos cenários a gente precisa de uma confiança tão extrema das informações que as filas coram pode ser a solução. Enfim, aí você tem que justamente entender o seu contexto de negócio, entender a sua infraestrutura que você vai operar com o AppChemical para poder tomar essa decisão mas olhe para esse caso, pense se vai ter necessidade de replay das informações milhões de mensagens sendo processadas por segundo ficando muito difícil rotear as mensagens, porque mesmo que o ReptMQ tenha todas aquelas exchanges, eu posso rotear de tantas formas, mas isso uma hora pode ser tão complexo, perder o sentido e até afetar o ReptMQ.

**[04:33]** Nós já dissemos sobre isso, pode ficar tão complexo e tantas filas existirem que você perde performance também, apesar que ele é preparado para poder lidar com esse roteamento para milhares de filas. Mas de um modo geral, nós temos uma ferramenta que é coringa, que hoje abrange vários casos de uso, com as filas clássicas, quorum e os streams.

---

← [Reprocessamentos com streams](../m08-streams/f418-m08-a24-reprocessamentos-com-streams.md) · [Introdução aos plugins](../m09-plugins/f418-m09-a01-introducao-aos-plugins.md) →
