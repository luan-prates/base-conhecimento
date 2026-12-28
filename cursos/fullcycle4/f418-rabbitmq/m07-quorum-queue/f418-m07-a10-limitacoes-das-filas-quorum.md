---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 10
titulo: "Limitações das filas quorum"
duracao: "04:55"
status: transcrita
conteudo_id: 16084
video_id: "3620ea14-c521-45b1-8257-56761cd207e0"
temas: []
---

# Limitações das filas quorum

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [Número de nós recomendados para filas quorum](../m07-quorum-queue/f418-m07-a09-numero-de-nos-recomendados-para-filas-quorum.md) · [Introdução aos streams](../m08-streams/f418-m08-a01-introducao-aos-streams.md) →

## Transcrição

**[00:00]** Nesta aula eu quero falar um pouco sobre as limitações das filas quorum, e é interessante pensar sobre essa questão de limitações, porque o RabbitMQ trabalha com vários tipos de filas. Nós temos aí as clássicas no mirrored, que não tem aquele comportamento que nós já falamos lá a partir da aqui neste capítulo, e os streams. Então, é uma ferramenta coringa, porque abrange vários tipos de filas que vão atender a muitos casos, ao contrário de outras ferramentas que só focam em um tipo de fila como esses aqui, e ela só vai atender a algumas situações. Então, é uma ferramenta muito versátil. Mas as limitações que nós vamos conversar elas vão ser vantagens que teremos nos streams, mas eu não quero falar especificamente disso agora, e as limitações servem também para as filas clássicas.

**[00:59]** O objetivo dessas filas não é armazenar milhões de mensagens para ficar dias ali consumindo. Não. O objetivo é chegar no estado vazio. É você esvaziar a fila ou deixar ela com o mínimo de mensagens. Qual o objetivo de uma fila de supermercado, de banco? É você esvaziando. ou deixar ela com o mínimo de mensagens. Qual o objetivo de uma fila de supermercado, de banco? É você esvaziando. É que às vezes as filas não esvaziam tão facilmente assim, mas vamos pegar o core do conceito, é você ir retirando as mensagens das filas. Por isso que ele não armazena essas mensagens depois que você consome.

**[01:47]** Então, quando eu tenho um cenário com milhões de mensagens que ficam empacadas no Web Team Kill, isso tende a degradar performance. Não é um cenário para você poder manter dias. É para já chegar e consumir. O objetivo é esse? Você não precisa exatamente consumir em uma velocidade incrível, mas é pra consumir aí com streams nós vamos conseguir essa situação também pensando num cenário em que você às vezes precisa fazer reprocessamentos auditorias você precisaria de todo o histórico da fila ao longo de auditorias, você precisaria ali de todo o histórico da fila ao longo de dias, ou até de semanas, não é recomendado também.

**[02:34]** Porque se ele está removendo a mensagem, você tem que ficar fazendo replicações dessa mensagem para múltiplas filas. E também isso é um problema, porque nós temos as exchanges, elas são muito eficientes, porque você pode propagar a mensagem para milhares de filas, mas isso tem a sua limitação. Você tem que pegar a mensagem, aquela mesma mensagem, e espalhar para milhões de filas para esses consumidores poderem ler. Isso é um problema. Isso pode degradar também a performance do Web Team Q, dependendo do nível que você está fazendo. A gente não tem um cenário em que, em uma fila, eu posso ter múltiplos consumidores recebendo essas mesmas mensagens. Então, para um cenário em que eu quero fazer reprocessamento, auditoria, que eu garanto as mensagens, não serve também.

**[03:26]** É porque volta a questão de remover as mensagens das filas. Então, nós temos esses cenários de work queue, você pode usar também o RPC, cenários básicos que você quer fazer uma notificação de eventos, mas não precisa fazer esse reprocessamento auditoria, então as filas quórum vão servir perfeitamente. Inclusive, até a título de curiosidade, na média dos benchmarks, normalmente eu vejo um throughput de 40 mil mensagens por segundo. Mensagens segundo, que é um número muito absurdo, né?

**[04:12]** Isso por causa dessas filas quórum aqui. Claro que isso depende de muitas coisas também, mas imagina, você está processando em um minuto vezes 60, que daria 240 mil mensagens por minuto. Então, é importante entender todos esses cenários para saber qual tipo de fila que você quer usar. O tipo padrão, você quer notificar alguma coisa e não precisa guardar essa informação por um tempo. O objetivo é já alguém consumir isso logo de cara. Mas depois nós vamos entender os streams, como ele vai completar todo esse arco aqui, fazendo com que o Raptime Kill seja essa ferramenta tão versátil.

---

← [Número de nós recomendados para filas quorum](../m07-quorum-queue/f418-m07-a09-numero-de-nos-recomendados-para-filas-quorum.md) · [Introdução aos streams](../m08-streams/f418-m08-a01-introducao-aos-streams.md) →
