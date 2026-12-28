---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 9
titulo: "Partition leadership"
duracao: "04:29"
status: transcrita
conteudo_id: 7189
video_id: "0cddada7-c9a1-432d-b4cb-39fba0785232"
temas: []
---

# Partition leadership

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Partições distribuídas](../m01-introducao/f327-m01-a08-particoes-distribuidas.md) · [Garantia de entrega de mensagens](../m01-introducao/f327-m01-a10-garantia-de-entrega-de-mensagens.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou um pouco mais sobre essa distribuição dos dados das nossas partições e talvez você deva ter ficado com uma dúvida. Ok Wesley, mas o broker caiu, eu tenho uma cópia, mas uma coisa é ter uma cópia, outra coisa é garantir alta disponibilidade. Como que isso é possível? Então vamos falar um pouquinho disso, vídeo bem rápido, mas para explicar isso um pouquinho no detalhe, como é que essa parada funciona. Seguinte, no Kafka a gente tem algo que a gente chama de Partition Leadership, ou seja, liderança das partições. Então vamos imaginar aqui que eu tenho o broker A, B, C e D, e você vai ver aqui que eu tenho essas partições que estão em azul aqui para mim. Então olhem bem as que estão em azul. O que que significa essas partições em azul? Essas partições em azul são as partições chamadas de leaders. O que isso significa? Significa o seguinte, quando o consumidor vai ler um tópico e esse consumidor vai ter que ler, por exemplo, a partição 1, necessariamente ele vai ler a partição leader. Então vamos ver aqui, por exemplo, a partição 1, aqui nesse caso, está tanto no broker A quanto no broker B, mas quando o consumidor for ler, não tem chance nenhuma, absolutamente nenhuma, de uma hora o consumidor ler às vezes do broker A ou às vezes do broker B. Never! O que vai

**[01:41]** acontecer vai ser o seguinte, ele sempre vai ler da partição leader, ok? Então isso aí é um ponto importante, eu posso ter 10 cópias dessas partições dos meus brokers, em diversos brokers. O grande ponto é, o consumidor sempre vai ler a partição leader. Aí, pra que então tem as outras cópias? Porque daí a gente cai na seguinte situação, o broker A caiu inteiro, na hora que o broker cair, o que vai acontecer? O Kafka vai perceber que ele caiu, muitas vezes com a ajuda do Zookeeper vai depender do momento que está acontecendo isso aqui, mas o que acontece? Ele vai ver que o broker A caiu, então ele vai falar o seguinte, opa, esse cara caiu.

**[02:27]** Quais eram as partições que esse cara tinha ali com ele? Ah, tinha a partição 1 das sales, qual outro local, qual outro broker que eu tenho essa partição 1? Ele fala, ah essa partição eu tenho uma cópia dela no broker B. Então, ok, a partir desse momento o broker B vira um líder e não mais um follower. Então a gente tem as partições do tipo líder e do tipo follower. A líder é a que sempre vai ser lida, o follower é a partição reserva. Quando o broker cair e a partição líder não conseguir ser lida, o Kafka vai fazer o sorteio, vai se organizar e vai falar, a partir de agora meu amigo, você é escolhida para que os caras consigam consumir, legal? Então essa que é a grande sacada de como todas essas coisas funcionam.

**[03:28]** Então a partir daí você já começa a pensar aqui, poxa vida, então se eu tiver diversos brokers e esses brokers tiverem na realidade diversas partições espalhadas, não tem problema eu ter downtime em alguns brokers, porque eu sempre vou ter essas cópias dessas partições e o Kafka sempre vai deixar disponível e o mais louco é que isso acontece assim, muito rápido, caiu aquele cara, na hora o Kafka já está disponibilizando o outro para ser lido com a partição ali para ele. Então essa parte é muito interessante para que você precise realmente entender em relação a essa parte de partition leadership. Então fica ligado porque é realmente importante e eu espero que você esteja gostando até agora, é um assunto bem denso, mas me encanta muito a beleza de como tudo isso foi arquitetado. Então vamos seguir em frente porque a gente tem mais coisa ainda pra ver.

---

← [Partições distribuídas](../m01-introducao/f327-m01-a08-particoes-distribuidas.md) · [Garantia de entrega de mensagens](../m01-introducao/f327-m01-a10-garantia-de-entrega-de-mensagens.md) →
