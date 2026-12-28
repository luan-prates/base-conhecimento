---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 12
titulo: "Mensagens persistentes"
duracao: "06:42"
status: transcrita
conteudo_id: 16003
video_id: "7342739e-78bd-493e-b8a8-fcf273af23eb"
temas: []
---

# Mensagens persistentes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Exchanges e filas duráveis](../m06-confiabilidade-e-persistencia/f418-m06-a11-exchanges-e-filas-duraveis.md) · [Publisher Confirms - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a13-publisher-confirms-teoria.md) →

## Transcrição

**[00:00]** Agora que nós já sabemos esse conceito de exchanges e filas duráveis, nós vamos ver a configuração que mais pega empresa. Eu já vi muitas empresas não tomarem cuidado com isso e perderem mensagens com uma configuração muito simples. Uma vez que você vê ali o durable e dá uma olhada na documentação, você sabe que está relacionado com o disco. e dá uma olhada na documentação, você sabe que está relacionado com o disco. Então, imaginando que a Exchange, principalmente a fila, está em disco, então a sua mensagem publicada também está. E isso é um erro, tá? Porque mesmo a fila estando armazenada em disco, você pode ter uma mensagem que fica somente na memória e não fica no disco.

**[00:45]** Então se o ReptMQ reiniciar, você perde todas as suas mensagens. Nós vamos fazer aqui um exemplo. E olha só, estou usando o que já foi usado aqui durante o curso. Nós fizemos publicação com o Send to Kiwi e o Publish. Então, estou pegando um exemplo lá atrás da Exchange Direct, em que nós publicamos mensagem na NFE Kiwi. Pode até rodar aqui o consumidor, mas não deixa o consumidor rodando. E vamos publicar sem consumir para a mensagem continuar lá. Então, eu vou rodar aqui o exemplo. Na verdade, é a mesma fila que eu tinha, as mesmas filas que eu tinha utilizado antes.

**[01:34]** Agora eu vou ter duas mensagens aqui. Vamos acessar a fila e eu vou fazer um getMessage das duas mensagens. Eu vou fazer um getMessage das duas mensagens. Para que a mensagem seja armazenada no disco, deve ter aqui o deliveryMode que não está aparecendo, provavelmente é um bug do painel, mas o deliveryMode precisa ser igual a 2, porque senão ele vai ficar em memória. O 2 significa persistente, porque ele vai estar armazenado em disco. Vamos fazer um teste agora. docker compose stop rabbitmq. Vou parar o rabbitmq e vou fazer um up-d. Vamos atualizar aqui a interface e vamos ver se a mensagem continua lá.

**[02:30]** Olha só, não tem mais mensagem. Ele está vazio, porque as duas mensagens não são persistentes. Está vendo aqui até na parte de publicação que tem o delivery mode que o 1 significa não persistente e o 2 persistente? Na verdade as bibliotecas não se preocupam muito com isso. Ela te dá ali, no caso do Node, o channel sent to query ou publish e o modo do Delivery Mode é não persistente e é aqui que as empresas é, você vai usando aqui confiando na biblioteca, mas não se atentou aos fundamentos então um belo dia você tem lá suas milhares de mensagens e do dia pra noite perdeu tudo, aí tem que pegar a aplicação produtora e publicar um monte de mensagens mais uma vez, reprocessar tudo, aí depois você não tem depotência.

**[03:40]** E aí o que acontece? Você gera informações duplicadas. Isso aqui é terrível. Então, tome cuidado com a lib que você está utilizando, independente da linguagem de programação, e veja qual é o modo padrão. No caso do MQP lib do Node, é não persistente. Então, no caso, para que a gente possa fazer o delivery mode igual a 2, no caso dessa lib, esse persistente é igual a true, dependendo da stack, você pode passar aqui a informação. Ele tem um delivery mode também se você quiser passar. Aqui ele tem a tipagem, pode ser um boolean, um number, um undefined, mas aí nós podemos passar assim que fica bem mais claro.

**[04:33]** Então agora vamos rodar novamente. Teremos as duas mensagens aqui de novo. E vamos pegar as duas mensagens. Na verdade, o modo não persistente era para aparecer aqui o delivery mode igual a 1. Isso é um bug aqui do RabbitMQ. Mas isso aqui que garante. Então, vamos fazer o teste novamente de stop ReptMQ e o up. Então, as mensagens têm que ficar lá.

**[05:27]** as nossas mensagens tem que ficar lá. Aí as mensagens continuam aqui da mesma forma que estavam antes. Eu já atendi muitas empresas com esses problemas. A gente fica perdendo mensagens e não sabe por que, se é aplicação, se é o Web Scheme Q, justamente porque nós precisamos entender esses modos aqui. Muitas vezes a gente vai no automático, vai usando ali a publicação, acho que a Lib por si só está garantindo segurança, veja, eu poderia criar uma fila não durable, posso fazer uma publicação de uma mensagem não persistente. A Lib, ela não está muito preocupando se você sabe ou não, ela te dá as ferramentas e você usa como você quiser. Então cada stack terá a sua forma de trabalhar, mas sempre ali na publicação que você faz essa configuração específica e a gente já viu também que na própria fila, dá pra poder também fazer aqui na Exchange, se eu for fazer aqui a publicação, eu posso pedir pro delivery mode ser igual a 2, tá?

**[06:37]** E aí eu garanto que essa mensagem é armazenada no disco.

---

← [Exchanges e filas duráveis](../m06-confiabilidade-e-persistencia/f418-m06-a11-exchanges-e-filas-duraveis.md) · [Publisher Confirms - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a13-publisher-confirms-teoria.md) →
