---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 12
titulo: "Situações complexas"
duracao: "04:14"
status: transcrita
conteudo_id: 9082
video_id: "dbaeeea1-8c34-46f0-9782-b8039ddd26ea"
temas: []
---

# Situações complexas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Garantias de entrega](../m04-resiliencia/f324-m04-a11-garantias-de-entrega.md) · [Transactional outbox](../m04-resiliencia/f324-m04-a13-transactional-outbox.md) →

## Transcrição

**[00:00]** E agora, pessoal, a gente vai falar um pouco sobre situações complexas, que às vezes a gente não pensa que podem acontecer, mas aquela história, quando a gente está pensando em resiliência, a gente tem que olhar todos os cenários. Se a gente não tomar nenhuma decisão, pelo menos a gente sabia que aquilo era um risco que a gente tinha, e a gente decidiu assumir esse risco. Então olha só, galera, isso aqui eu gostaria de deixar muito claro para você. Quando a gente está pensando em resiliência, existem duas coisas que podem acontecer. Você saber que aquele risco existe, intencionalmente, e intencionalmente você não fazer nada para mitigar, porque você acha que aquele risco é mínimo, e se acontecer uma vez ou outra, você está disposto a assumi-lo.

**[00:54]** E existe um outro caso em relação à resiliência, que você nem sabe que aquele problema pode existir, então você não sabe se você pode assumir aquele risco ou não. Então as dicas que eu estou trazendo aqui para você é que você tenha ciência que há diversos riscos, e eu quero que você conheça esses riscos para você poder tomar a decisão intencionalmente, dizendo, eu posso assumir esse risco ou eu não posso assumir esse risco. Se você não puder assumir esse risco, você vai ter que rebolar, vamos dizer, para contornar esse tipo de problema quando ele aconteça, legal?

**[01:39]** Então quais são essas situações complexas? Tem algumas situações complexas que eu acho que algumas pessoas sempre pensaram. O que acontece se o seu message broker cair? Você está trabalhando de forma assíncrona, sei lá, com o RabbitMQ, com o Kafka, e daí o Kafka cai. Ah, Wesley, mas o Kafka tem líder, tem followers, tem isso, tem aquilo. Ah, não tem problema, caiu lá a Confluent, caiu o datacenter da Amazon, onde estava rodando o seu Kafka, e todos aqueles caras caíram junto, e você ficou sem message broker. Como que o seu sistema, que manda mensagens toda hora, para o message broker vai se comportar? Você já tentou pegar o seu sistema, arrancar o message broker e ver se ele vai travar, se ele não vai, ele vai perder mensagem, o que vai acontecer, legal?

**[02:33]** Outra coisa, você vai perder mensagem ou não? Se o seu message broker cair, esse é um grande ponto, o seu sistema vai ficar fora do ar? Você consegue perceber, galera, que existem situações muito loucas, e se você não mitigar esses riscos, aquela história, normalmente aquela Lady Murphy, exatamente onde você não cobriu o problema, que o problema pode acontecer. Esse exemplo aqui do message broker é somente um exemplo que às vezes a gente conta com o sistema de mensageiria, e você pensa, poxa, o sistema de mensageiria é um dos principais sistemas da empresa, esse aqui é o único que não vai cair, e daí um dia cai, e daí o que acontece com todos os outros sistemas aqui, legal?

**[03:29]** Então, como que eu consigo garantir resiliência caso o seu sistema de mensageiria caia durante o expediente? Na hora que tem mais transações, na hora que tem mais mensagens, como que você consegue garantir que você não vai perder essas mensagens? É aquela história, você manda a mensagem naquela parte de garantia de entrega, mas ele não te retorna que a mensagem foi entregue. E aí, o que você vai fazer nesse seu sistema? Legal? Então, isso aqui é apenas para você pensar em como que você pode trabalhar caso isso aconteça. Eu quero que você reflita um pouquinho antes de avançar.

---

← [Garantias de entrega](../m04-resiliencia/f324-m04-a11-garantias-de-entrega.md) · [Transactional outbox](../m04-resiliencia/f324-m04-a13-transactional-outbox.md) →
