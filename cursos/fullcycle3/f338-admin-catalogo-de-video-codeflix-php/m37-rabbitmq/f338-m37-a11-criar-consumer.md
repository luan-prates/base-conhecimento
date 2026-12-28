---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 11
titulo: "Criar consumer"
duracao: "05:48"
status: transcrita
conteudo_id: 9363
video_id: "c4e5a088-efb8-4300-9bbb-2e2a36871883"
temas: []
---

# Criar consumer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Bônus criar exchange e queue e fazer o bind automaticamente](../m37-rabbitmq/f338-m37-a10-bonus-criar-exchange-e-queue-e-fazer-o-bind.md) · [Criar comando do rabbitmq](../m37-rabbitmq/f338-m37-a12-criar-comando-do-rabbitmq.md) →

## Transcrição

**[00:00]** Agora para encerrar aqui o nosso package, ou seja, o nosso serviço gmqp, onde a gente utilizou aquele package lá, o que é que nós vamos fazer agora? A gente vai criar o nosso consumer. Então o nosso consumer a gente vai criar a exchange, vamos criar kiwi e vamos fazer o bind das duas. Ou eu posso constarar que a exchange dirige, enfim, eu quero criar algo aqui diferente. Então vamos aqui dentro de app, services, vamos aqui dentro de gmqp, esse aqui é o nosso package, esse aqui é o nosso método consumer, vamos criar esse cara. Hoje eu tenho aqui o kiwi, a exchange e uma clouser, ou seja, o que é que eu preciso fazer? Então, o processo vai ser bem semelhante a esse daqui, declarar um com o outro, fazer bind, enfim.

**[00:47]** Como eu estou recebendo aqui já a nossa exchange, então eu vou constar que essa exchange existe, mas saiba que eu posso criar a exchange, exatamente como a gente fez ali em cima, veja aqui, aqui eu posso criar uma exchange, declarar uma exchange, aí vai de cada caso. Então vamos configurar aqui, declarar a nossa kiwi, vou copiar daqui, onde a gente declarou a nossa kiwi, aqui a gente declarou a exchange, nem precisava porque essa exchange existe, mas enfim, se ela não existisse eu ia criar aqui para a gente, e vamos lá, passo um dis, panel, kiwi, declare, declarar a nossa kiwi, qual que é o nome da nossa kiwi? Então vamos aqui, primeiro parâmetro que ele espera é kiwi, aqui é o nosso parâmetro kiwi, segundo parâmetro passivo, deixar com o valor de full, aliás, como eu estou passando o nosso nomeado, deixa eu só ver o que eu posso mudar aqui, durable, vou deixar esse durable como true, vou mudar isso dos valores de full, o resto eu vou deixar mais, durable exclusivo, e auto delete, eu vou mudar para auto delete, auto delete, passa para falso com o valor de full é true, ok, é o que eu já percebi em vários outros projetos, então é o que eu fico tranquilo para passar, a gente passa a kiwi, falando que ela é durável e auto delete, falso, mudou o valor de full, beleza, então aqui a gente declarou a nossa kiwi, se essa kiwi não existe ele vai criar ela exatamente onde está passando aqui, agora

**[02:29]** eu vou fazer um bind dela nessa exchange, ou seja, exatamente como faz aqui, kiwi bind, então eu pego essa kiwi, essa kiwi a gente pode criar aqui, ou seja, eu estou criando aqui caso ela não exista e estou fazendo um bind na exchange, lembrando que a gente pode criar a exchange também, vale a pena fazer isso, e esse parâmetro aqui também me permite passar um route key, caso eu queira, ou seja, esse consumer, eu vou ter um route key para receber ele, se eu tiver eu posso receber esse route key aqui, ou seja, o key dessa rota para chegar nela é um key específico, olha lá no nosso microserviço, ele tem um route key, inclusive aqui, no nosso arquivo de configuração a gente declarou o nosso route key, esse key name, então eu vou pegar esse valor aqui, lembrando que eu posso pegar aqui, ou eu poderia também pegar esse valor e ver o parâmetro, faz, fig microservices.kiwiName e agora sim, se eu trabalhar com parâmetros, acho que fica melhor aqui para a gente, fica mais visível, a gente melhora, aqui é o kiwi, esse aqui é a exchange, e esse daqui

**[04:10]** é o exchange e route key, então, fica um pouco mais verboso, mas fica melhor também de ver, então eu criei a kiwi, fiz o bind dela com o exchange, utilizando o route key, e agora eu simplesmente faço o nosso close, então closeChannel e closeConnection, pronto, com isso o nosso consumer está pronto, não precisa mudar mais alguma coisa, não, uma coisa importante né, a gente tem o nosso close aqui, mas eu nem recebi esse callback, então o que a gente vai fazer, vou usar um micro, aqui eu pego o nosso channel, eu verifico que ele tem alguma conexão, ou seja, ele está consumindo alguma coisa, ou seja, tem algum consumo ainda dessa kiwi, ou seja, o nosso consumer ainda está utilizando algo, enquanto ele estiver utilizando algo, ou seja, estiver consumindo algo da nossa fila, eu faço um channel e aqui eu faço um await, e mando ele esperar, enquanto eu tiver alguma coisa para consumir, ele continua consumindo, pode esperar aí nesse processo, basicamente é o que eu pego lá daqueles arquivos de demo, esse package aqui, o importante mesmo é você entender o conceito, como funciona, é, acho que agora sim, agora sim de verdade acho que está pronto, e é isso, então com isso a gente tem o nosso consumer pronto.

---

← [Bônus criar exchange e queue e fazer o bind automaticamente](../m37-rabbitmq/f338-m37-a10-bonus-criar-exchange-e-queue-e-fazer-o-bind.md) · [Criar comando do rabbitmq](../m37-rabbitmq/f338-m37-a12-criar-comando-do-rabbitmq.md) →
