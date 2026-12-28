---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 7
titulo: "Padrão Pub Sub"
duracao: "08:38"
status: transcrita
conteudo_id: 15890
video_id: "91caa35a-e247-45f2-bbc6-59bef512a5c4"
temas: []
---

# Padrão Pub Sub

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Padrão Queue](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a06-padrao-queue.md) · [Padrão Work Queue](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a08-padrao-work-queue.md) →

## Transcrição

**[00:00]** Ao longo do curso, nós já falamos do padrão Pub-Sub. Muitas vezes, eu quero deixar bem claro essas questões, porque a gente vai falando sobre fila, comunicação assíncrona, Pub-Sub, parece que tudo está misturado, eles estão relacionados, mas cada um tem a sua definição e tem as suas devidas diferenças. Nós já vimos que fila carrega o DNA de comunicação assíncrona, mas fila é uma estrutura de dados justamente que está incorporando esse conceito, mas nós podemos trabalhar com filas sem ter comunicação assíncrona. Então vamos falar sobre o PubSub. Nesse cenário, nós vamos trabalhar com comunicação assíncrona, então eu quero que um produtor de uma mensagem publique uma mensagem para consumidores interessados.

**[00:49]** Eu posso ter vários consumidores interessados. Então no caso do ReptMQ vai acabar indo para uma Exchange, da Exchange vai para a fila, mas essa mensagem, uma cópia dela, pode ser publicada em várias filas, permitindo que vários consumidores diferentes, é muito importante a gente entender isso, uma fila pode ter vários consumidores. Às vezes eu estou consumindo aqui a mensagem na minha aplicação de NFE, então eu posso ter vários consumidores da minha aplicação de NFE. Então, eu posso ter vários consumidores da minha aplicação de NFE para fazer o processamento. Agora, se essa mensagem precisa ir para uma outra aplicação, então é necessário fazer uma cópia dessa mensagem para N filas que estão interessadas. Então, essa outra aplicação dessa fila aqui pode ter N consumidores, quanto seja necessário.

**[01:49]** Se tiver outra fila, o mesmo sistema. Então, o PubSub incorpora totalmente o DNA de uma comunicação assíncrona e permite que todo mundo se inscreva, a gente está falando tópico, num assunto, para que ela receba aquela notificação daquela mensagem. O RabbitMQ organiza as coisas dessa forma. Outras aplicações vão organizar de outra forma, mas o ponto é que eu tenho que ter, então, desacoplamento entre produtor e os consumidores, eles vão ter seu ciclo de vida totalmente diferente, podem ser linguagens totalmente diferentes, vão ter seus requisitos de hardware totalmente diferentes uns dos outros.

**[02:42]** Aí eu tenho resiliência, porque se eles não tiverem de pé a ferramenta, eu vou ter uma ferramenta intermediária, isso é muito importante. No caso de uma comunicação assíncrona que o PubSub está incorporando, eu vou ter um intermediário que vai fazer essa comunicação. Eu só vou ter essa independência se eu tiver um broker aqui no meio. Se não, eu não consigo ter essa comunicação assíncrona. Então, ele que vai fazer a entrega das mensagens a todos os interessados. Eu posso ter, então, 100 mil filas interessadas. Eu vou publicar essa mensagem e ele vai fazer a cópia para todo mundo. Nós vamos ver isso aqui no curso ainda, mas eu vou fazer aqui uma configuração breve e já é legal já vermos como que funciona isso. breve e já é legal já vermos como funciona isso. Então aqui no ReptMQ eu limpei as minhas duas filas mostrando como funciona isso. Você pode vir aqui em cada fila e fazer um purgeMessages, ele faz a limpeza da fila, uma operação perigosa, porque você perde todas as suas mensagens. Eu fiz no hello e no products. Nós podemos usar aqui uma exchange, que é a Exchange Fanout.

**[03:49]** Nós já aprendemos isso aqui no curso, que ela, uma vez ligada com as filas, replica para todo mundo. Então nós vamos fazer aqui um bind. Aqui em binds eu vou fazer um bind com a amq fanout routing key vazia, pronto. Venho na de produto, coloco a amq fanout e bind. Então está descrito aqui o meu bind. Aí agora no nosso projeto, eu dupliquei o exemplo anterior, no produtor nós publicamos 10 mil mensagens, ele vai executar aqui o produtor e etc.

**[04:45]** Então a minha publicação agora é diferente. Eu vou tirar esse queue que eu não preciso mais dele. O assert queue também não, porque eu já tenho a fila existente lá, apesar que eu acho que... é, vamos colocar pelo menos essa fila aqui, né? Seria interessante, na verdade, que a gente tivesse aqui um hello, kiwi hello, e kiwi products. e que o produtos eu posso fazer aqui a sessão para as duas para garantir que elas estejam criadas né aí tem a questão do bairro de bairro tem que ser feito na interface do RabbitMQ Management com a Exchange Fanout.

**[05:50]** Tem como fazer isso via código, mas eu não vou fazer no momento. Tem as 10 mil mensagens. A hora de publicar, não vou publicar diretamente na fila. Eu publico na Exchange e a Exchange replica. Então, olha só, eu estou publicando e ele faz o... quem está inscrito na Exchange vai receber Exchange replica. Então, olha só, eu estou publicando, ele faz o... quem está inscrito na Exchange vai receber as mensagens. Então eu coloco aqui publish com amq fanout routing key vazia, como nós colocamos lá, mais a mensagem. Então não mudou muita coisa, só mudou esse trecho aqui. Aí agora eu faço o meu npm node mon apontando para o meu producer. Ok. Agora nós vamos ter que ver aqui a mensagem duplicada nos dois.

**[06:39]** Veio aqui os 10 mil. Aqui eu perdi o meu... Aqui eu perdi o meu bind aqui, né? Então, vou criar novamente. E vou publicar. e vou publicar. Agora uma vai ter 10 mil até 20. Acho que eu tinha feito alguma configuração com o hello aqui, que eu não cliquei em bind corretamente. Mas se eu tiver aqui milhares de filas, todas as mensagens são duplicadas.

**[07:25]** Então, isso é o PubSub. Todo mundo que se inscreveu recebe a notificação. O WebChame aqui permite esse roteamento, essa duplicação. No roteamento, eu posso redirecionar a mensagem só para algum lugar. A duplicação pode estar relacionada com o roteamento. Estou roteando para várias filas. Então, ele vai duplicar essa mensagem para várias filas. Então, nós estamos incorporando comunicação assíncrona nisso. Não tem como trabalhar com PubSub sem comunicação assíncrona. E ainda filas, porque eu posso trabalhar com PubSub sem ter filas. Eu posso justamente passar aqui para o meu consumidor sem ter esse sistema de armazenamento em filas aqui.

**[08:18]** Posso usar outras abordagens. A fila é um modo de trabalhar. Então tudo isso já explode em nossa cabeça, esclarece muito bem. Nós temos vários conceitos sendo utilizados aqui. Isso vai fazer agora você pesquisar as coisas de uma forma melhor e conversar, ver tecnologia nesse ponto aqui de uma outra forma.

---

← [Padrão Queue](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a06-padrao-queue.md) · [Padrão Work Queue](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a08-padrao-work-queue.md) →
