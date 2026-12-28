---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 5
titulo: "Criando interfaces na infra para nao depender de packages"
duracao: "07:45"
status: transcrita
conteudo_id: 9357
video_id: "1a9bc0e9-344f-4164-83bf-f991f78e2c79"
temas: []
---

# Criando interfaces na infra para nao depender de packages

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Instalar e configurar package de php amqp](../m37-rabbitmq/f338-m37-a04-instalar-e-configurar-package-de-php-amqp.md) · [Conectar ao rabbitmq](../m37-rabbitmq/f338-m37-a06-conectar-ao-rabbitmq.md) →

## Transcrição

**[00:00]** Agora, a gente vai criar o nosso serviço onde a gente vai realmente utilizar aquele package, mas antes de qualquer coisa, não é porque a gente agora está na nossa camada de infra que eu tenho um pouco mais de liberdade, que a gente vai esquecer os princípios do SOLID e coisas do tipo. Então, para seguir a mesma linha que a gente pegou até o momento, o que eu vou fazer? Vou trabalhar com interfaces, como o migrante-serviços, migrante-serviços é um novo diretório chamado amqp, que é o protocolo que a gente vai trabalhar aqui para a comunicação entre os microserviços. Aqui dentro eu vou criar um amqp interface, e essa interface aqui que eu vou utilizar ela de forma que eu não utilize diretamente o package, ou seja, sabe aquele package que a gente instalou na aula passada?

**[00:55]** A gente instalou, fez a configuração, tudo bonitinho? Então eu não vou utilizar ele direto, eu vou utilizar sempre a interface, se um dia eu tiver que mudar o package, estou em paz, lá sempre a gente vai mudar quem faz o bind, quem faz o nosso di. Amqp interface, beleza, então esse que é o básico da nossa interface, eu já defini que ela vai ter, então a gente tem um producer, eu vou ter dois producers, um producer, ele vai conseguir tanto criar a nossa exchange, conseguir fazer o bind com a fila, sabe aquele processo que a gente fez lá no início, desse módulo aqui, desse capítulo?

**[01:50]** Quando a gente criou a nossa exchange, chamada dlx, pegou aquela que o microserviço Dingolem criou, chamada video, fez o bind das duas, esse producer nosso vai fazer isso pra gente automático. Então ele vai contar aqui pra gente, retorno void, eu vou ter aqui um chamado producer fanal, esse daqui não vai fazer, ou seja, não vai fazer esse bind, e por último eu vou ter aqui um consumer, ele vai ser o que vai consumir, ou seja, ele vai ser o próximo etapa desse nosso módulo aqui, que vai consumir os dados retornados pelo outro microserviço. Então o que a gente vai precisar aqui?

**[02:38]** Primeira coisa, eu vou precisar da query, qual que é a query que é, vou deixar na linha de baixo, ping, eu vou deixar na linha de cima mesmo, ping, query, o que mais? Quando eu for produzir uma nova query, então eu vou precisar da query, eu vou passar um array como payload, que são os dados, vou chamar de message, como é que é payload? Eu acho que fica mais coerente, payload, são os dados que eu estou mandando de um microserviço pro outro. Preciso passar qualquer exchange, então print, qualquer exchange, exchange, beleza, no nosso fanout a mesma coisa, ele vai fazer a mesma coisa, a diferença é que um vai criar a exchange e fazer o bind, e o outro simplesmente vai considerar que já existe, que é o que a gente vai ultimamente utilizar aqui, e já trabalhar justamente com o fanout, ou seja, vai trabalhar diretamente com queues do tipo fanout.

**[03:38]** Então eu vou precisar da query, vou precisar do payload e exchange, beleza, no nosso consumer também vou precisar da query, da exchange, então vou passar aqui a nossa query, a exchange e agora no nosso consumer eu vou passar um terceiro parâmetro que é uma clouser, ou seja, uma função de callback que eu vou mandar pra dentro do nosso consumer, pra falar assim, quando chegar uma mensagem nessa query, eu não preciso de payload aqui, eu preciso da exchange na verdade, estou confundindo, string, exchange, quando chegar uma fila nova nessa query, nessa exchange, faz isso, ou seja, eu vou passar pra dentro dela uma função de callback, uma clouser, então eu vou pegar aqui uma clouser, clouser, vou chamar aqui de, por exemplo, callback ou clouser, é isso, vai ficar muito mais claro quando a gente implementar.

**[04:41]** Então a gente já tem a nossa interface, deixa eu ver se dá tempo, então eu vou criar aqui o nosso serviço, agora a gente pode colocar o serviço com o nome do package mesmo, bem didático mesmo, o que ele faz, qual que é o nome do nosso package, vou pegar aqui pra lembrar, composer.json, fez a instalação do nosso, tá bom que a gente confere se realmente fez a instalação, PHP, MQP, lib, vou criar uma clouser com esse nome, PHP, MQP, lib, ou simplesmente pegar PMQP, com o sufixo service, interface, app, services, MQP, ele já vai implementar a nossa interface, uma vez que implementou, ele já cheguei comigo, porque agora eu preciso implementar os métodos dela, se o VSCode consegue me ajudar a completar, não consegue, não tem problema, simplesmente copio aqui, e devolvo pra cá, já vou deixar pra implementar, nossa clouser, eu preciso importar ela, essa é a função de callback

**[06:25]** que a gente vai processar aqui dentro, beleza, e agora o que é que eu preciso fazer, simplesmente fazer o bind, como que a gente faz isso, a gente vem lá no nosso provider, então dentro de providers, app providers, a gente tá deixando aqui dentro de nosso app service provider, aliás a gente criou um provider específico pra isso, chamado CleanAccessProvider, vou continuar aqui, essa mesma pegada, então, a gente tem um bind repositório organizadinho, então eu vou criar aqui, nossos binds do service, de forma que a gente trabalha desacoplado, assim que eu tiver que mudar o package, simplesmente mudo essa clouser aqui, não a interface, vem aqui e muda o bind, eu faço isso, app, bind, então eu vou passar a nossa clouser destrata, que é justamente a nossa AMQP interface, quando eu injeto ela em qualquer lugar, eu vou utilizar essa clouser que a gente acabou de criar, que é a nossa AMQP service, pronto, com isso a gente já fez nosso bind aqui com sucesso, é exatamente o que a gente precisa, e aqui eu posso utilizar aquele package sem medo algum, então é isso aí e bora pra nossa próxima aula.

---

← [Instalar e configurar package de php amqp](../m37-rabbitmq/f338-m37-a04-instalar-e-configurar-package-de-php-amqp.md) · [Conectar ao rabbitmq](../m37-rabbitmq/f338-m37-a06-conectar-ao-rabbitmq.md) →
