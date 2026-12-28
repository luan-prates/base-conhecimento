---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 11
titulo: "Garantias de entrega"
duracao: "09:23"
status: transcrita
conteudo_id: 9081
video_id: "07813a9f-142e-4986-a418-58edc9adeaba"
temas: []
---

# Garantias de entrega

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Retry](../m04-resiliencia/f324-m04-a10-retry.md) · [Situações complexas](../m04-resiliencia/f324-m04-a12-situacoes-complexas.md) →

## Transcrição

**[00:00]** Bom pessoal, primeira coisa que eu vou falar pra você, no vídeo anterior onde a gente estava falando sobre garantia de entrega com políticas de retry, eu mostrei aqueles gráficos mas eu não falei da onde que esses gráficos eram, basicamente eram de benchmarks de um camarada ali, de um artigo da Amazon. Eu vou deixar aqui pra vocês essa referência pra vocês clicarem e poderem ver esse artigo na íntegra. Pessoal, seguinte, ainda falando sobre garantia de entrega, eu vou usar o exemplo do Kafka aqui, mas poderia ser outro sistema de mensageria, de string de dados.

**[00:51]** O que que eu estou falando, o que que eu estou querendo dizer, o que eu estou querendo dizer pra vocês é que quando a gente vai mandar uma mensagem pra um message broker, ou seja, a gente trabalha de forma síncrona pra evitar perda de mensagens e de repente você pode perder sua mensagem simplesmente por desconhecer o seu sistema de mensageria. E aqui eu quero dar um exemplo pra vocês de como um único parâmetro pode afetar completamente a forma de como você trabalha. E pelo fato de você não ter pesquisado, não ter aprendido um pouco mais a fundo como funciona o seu message broker, você pode realmente se complicar e perder uma transação valiosa.

**[01:44]** Normalmente eu costumo falar que uma transação, penso que cada transação vale um milhão de reais. E aí, você gostaria de perder essa transação? Acredito que não. Então deixa eu dar um exemplo aqui no caso do Kafka, como você vai perceber como um único parâmetro muda completamente o funcionamento dele. Então vamos imaginar o seguinte, eu tenho o meu produtor, ele vai mandar uma mensagem e na mensagem, na hora que eu vou mandar, tem um parâmetro lá, na hora que eu vou fazer a configuração, onde eu quero fazer um acknowledge, o que significa? Significa que quando eu vou mandar uma mensagem, se eu falar aqui o ack, o ack é zero, ele significa none, ou seja, sem nenhum acknowledgement, ou seja, eu mando uma mensagem pro Kafka, pro meu broker, e o meu broker, ele não vai dar nenhuma resposta pra mim se essa mensagem chegou.

**[02:44]** Então basicamente eu estou chutando, eu mando um monte de mensagem e eu não tenho certeza se todas as mensagens que eu enviei, elas chegaram lá. De uma forma ou de outra, existem casos que você pode até aceitar perder transações, principalmente porque quando você trabalha dessa forma, você consegue enviar muito mais mensagens, porque você não tem que esperar o outro cara te responder pra garantir que aquela mensagem chegou, legal? E quando que eu posso ter algo dessa forma? Vou dar um exemplo bem claro aqui pra você, não estou dizendo que por exemplo o Uber ou o iFood trabalham dessa forma, mas eu vou dar um exemplo aqui que talvez faça um pouco de sentido.

**[03:31]** Vou imaginar que eu tenho um entregador, e a cada meio segundo, ele dispare ali a localização dele, e disparar essa localização, ele dispara ali direto pro Kafka da vida, show? Vou imaginar que ele começa a disparar essas localizações e algumas vezes ele perde essa localização, ou seja, chega no Kafka, dá algum erro e ele não garantiu a entrega e perdeu. Você acha que vai fazer muita falta ele perder uma localização ou outra? Acredito que não, porque o tempo todo é mandado a localização do cara, então perder uma ou outra não vai afetar o sistema como um todo.

**[04:20]** Agora, se fosse uma transação de um milhão de reais, com certeza eu gostaria de ter mais garantia que essa mensagem chegou, legal? Então aqui é quando a gente trabalha com X, zero ou none, normalmente a gente manda mensagem e esquece, normalmente a gente chama isso de fire and forget, ou seja, eu disparo e esqueço, legal? Agora, a gente tem um outro caso aqui, que é o seguinte, eu mando a mensagem, no caso do Kafka, a gente tem um broker que é o líder e os outros são followers, ou seja, esse aqui é o cara que realmente vai receber a mensagem. Com o EC1, o que acontece, que é o EC do líder, vai acontecer o seguinte, eu mando a mensagem, o líder vai receber essa mensagem, aí ele vai, assim que ele persistir a mensagem, ele vai retornar uma mensagem para o producer falando, ô meu amigo, sabe aquela mensagem que você me mandou?

**[05:26]** Então, chegou aqui, tá tudo certo, e daí você fica mais tranquilo porque a mensagem chegou ali no nosso message broker. Então você vai perceber que a gente tem uma proteção muito maior do que esse caso aqui, legal? Porém, o que acontece, a vida é uma caixinha de surpresas, a gente pode ter uma situação muito maluca, vai imaginar que a gente está mandando um monte de mensagem aqui para o líder, o líder está confirmando essa mensagem, mas uma das mensagens, assim que o líder confirmou e recebeu, ele caiu do ar, fritou o HD, aconteceu alguma coisa, e não deu tempo dessa bendita mensagem ser replicada para os followers.

**[06:15]** Então por mais que o líder tenha confirmado que a mensagem chegou, a mensagem foi perdida. Olha só que loucura. E aqui a gente já tem menos performance, porque a gente tem que esperar uma confirmação. Então aqui tem menos performance do que essa versão. Por outro lado, aqui a gente tem já uma segurança muito maior da entrega, mas mesmo assim pode acontecer algum incidente ou outro que a gente perca essa mensagem, legal? Lembre-se galera, é um parâmetro, 0, 1, e agora a gente tem o terceiro caso aqui, o terceiro caso ele é chamado de all ou menos um, o que acontece aqui na história?

**[07:05]** Eu mando a mensagem para o líder, o líder recebe, aí o líder manda essa mensagem para os followers, os followers recebem, confirmam para o líder que a mensagem foi sincronizada, e aí sim o líder manda essa mensagem aqui para o producer. O que isso significa? Significa que agora não tem erro. Eu mando uma mensagem com menos um, se eu recebo a confirmação, significa que eu tenho certeza que essa mensagem foi replicada em todos os followers, e se o líder cair agora aqui, não tem problema porque eu sei que os followers têm uma cópia da mensagem.

**[07:54]** Obviamente esse caso aqui é o mais custoso em relação à performance, pelo fato de todas as confirmações, mas eu tenho uma garantia mais completa, aqui eu tenho uma garantia mais intermediária e aqui eu não tenho garantia de entrega. Então perceba que um parâmetro muda completamente o comportamento de como você vai trabalhar, e você, e muitas vezes não é você quem vai escolher esse bendito parâmetro, isso tem que estar alinhado com a área de risco da empresa. Como o seu gestor está falando, e se você for um gestor você tem que pensar muito bem, às vezes tem que falar com diretoria para explicar o que pode acontecer, legal?

**[08:47]** Então garantia de entrega é algo muito importante, e isso aqui que eu estou falando é no Kafka, o RabbitMQ trabalha de outra forma, então garantia de entrega de mensagens é algo sério, e às vezes a gente não tem nem ideia que essas coisas existem. Eu dei esse exemplo do Kafka, mas existem outros exemplos que você hoje em dia pode estar trabalhando e nem sabia que essas paradas de direito existiam, beleza? Então fica aqui essa dica em relação à parte de garantias de entrega. Um grande abraço e até o nosso próximo vídeo.

---

← [Retry](../m04-resiliencia/f324-m04-a10-retry.md) · [Situações complexas](../m04-resiliencia/f324-m04-a12-situacoes-complexas.md) →
