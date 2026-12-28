---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 14
titulo: "Garantias de recebimento"
duracao: "05:57"
status: transcrita
conteudo_id: 9084
video_id: "bc359873-3c6c-437f-8567-ef44afce95fd"
temas: []
---

# Garantias de recebimento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Transactional outbox](../m04-resiliencia/f324-m04-a13-transactional-outbox.md) · [Idempotência e políticas de fallback](../m04-resiliencia/f324-m04-a15-idempotencia-e-politicas-de-fallback.md) →

## Transcrição

**[00:00]** Bom pessoal, até agora a gente falou sobre garantia de entrega, então quando eu mando a mensagem. Mas como é que eu tenho a garantia de recebimento? É isso aí. A gente tem que garantir, e conseguir inclusive falar para o message broker, que esse cara recebeu a mensagem. Novamente galera, olha só que muito louco, eu sempre tenho que pensar em resiliência de forma intencional. Muita gente deixa essas coisas para depois, e novamente, é aquele um parâmetro extremamente simples que vai fazer toda a diferença aí no seu dia a dia, e que você tem que estudar mais a fundo o seu message broker, legal?

**[00:51]** Eu vou dar um exemplo aqui para vocês, aqui no caso do RabbitMQ, o que acontece é o seguinte, imagina que você é um consumidor, e você está consumindo diversas mensagens ali de um RabbitMQ da vida, e aí você recebe essa mensagem, aí naquele momento que você recebeu, o seu software deu um erro, ou aquele pod caiu, aconteceu qualquer coisa, o que vai acontecer com essa mensagem? Você não conseguiu processar, mas você já tirou essa mensagem do message broker.

**[01:36]** Consegue perceber o problema? Então essa mensagem vai ser perdida, principalmente se você estiver trabalhando com algo que a gente chama de auto-ack, auto-acknowledgement, ou seja, esse auto-ack faz com que o sistema de mensageria já dê um purge, já descarte aquela mensagem que você recebeu. Um único parâmetro, agora a gente tem uma outra situação, se a gente mudar esse auto-ack para falso, o que vai acontecer?

**[02:21]** Você vai receber essa mensagem, você vai sair do ar, mas quando você voltar para o ar, você vai receber a mensagem ainda, por quê? Porque você não confirmou que você recebeu essa mensagem para o message broker, olha só que muito louco, entendeu? Porque o auto-ack estava falso, então na prática, no dia a dia, o que vai acontecer? Você vai receber a mensagem, vai fazer o processamento que você precisa, se você cair do ar, você recebe de novo a mesma mensagem, assim que você terminar o processamento que você quer, você vai fazer um commit e aí sim o message broker vai saber que você recebeu e que ele pode jogar fora aquela mensagem.

**[03:12]** Então nunca trabalhem com auto-ack, porque você vai ter um grande problema aí e isso aí é também algo a se pensar quando a gente está falando em resiliência. Então a parte de garantia de recebimento quando você é um consumidor, você também que tem que ter esses macetes, legal? Um outro caso que pode acontecer aqui também é referente ao pre-fetch, o que é isso no final das contas? Quando você está recebendo uma mensagem, você não vai ficar recebendo essa mensagem de um em um, porque você tem que ficar abrindo a comunicação o tempo inteiro, vai recebendo de um em um, é muito ruim.

**[03:58]** Então normalmente você vai receber essas mensagens em um batch de mensagens, vamos imaginar de 100 em 100, mas o que vai acontecer? Você vai receber essa mensagem de 100 em 100 e o seu consumidor vai processando essas mensagens, aí vamos imaginar que o seu consumidor, o hardware dele ou a forma como você desenvolveu o software não está conseguindo processar muito bem, ele está muito lento, aí o que vai acontecer? O sistema de mensageria vai falar, puxa vida hein, o Wesley ainda não confirmou que ele recebeu essa mensagem, ele não deu aquele commit, sabe o que eu vou fazer? Eu vou reenviar essas 100 mensagens, e aí ao invés de te ajudar, porque você já está afogado nas mensagens, você vai ficar mais afogado e ainda vai receber mensagens repetidas.

**[04:56]** E aí você obviamente não vai conseguir dar commit, o que vai acontecer? Ele vai mandando mais e mais mensagens até o seu consumidor cair. Então você vai ter que saber quantas mensagens o seu consumidor consegue consumir por vez, faça teste de estresse, verifique quanto você tem de hardware, etc, etc, por que? Porque você vai ter que ter e saber qual é o número ideal de prefetch para você ter a melhor performance e ter o menor risco de você ficar fora do ar por conta de mensagens que vão sendo encavaladas e mandando ali em batch para você, legal? Então tome cuidado com isso em relação a essas garantias de recebimento, porque também é uma pegadinha muito forte e às vezes a gente deixa passar, beleza?

**[05:54]** Um grande abraço e é isso aí!

---

← [Transactional outbox](../m04-resiliencia/f324-m04-a13-transactional-outbox.md) · [Idempotência e políticas de fallback](../m04-resiliencia/f324-m04-a15-idempotencia-e-politicas-de-fallback.md) →
