---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 20
titulo: "Entendendo estratégias de reprocessamento de mensagens"
duracao: "14:14"
status: transcrita
conteudo_id: 12193
video_id: "c96cd561-0729-41b3-b14d-5ad37b078c76"
temas: []
---

# Entendendo estratégias de reprocessamento de mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Dicas sobre testes nos consumidores](../m26-rabbitmq/f344-m26-a19-dicas-sobre-testes-nos-consumidores.md) · [Usando filter para capturar erros dos consumidores](../m26-rabbitmq/f344-m26-a21-usando-filter-para-capturar-erros-dos-consumidores.md) →

## Transcrição

**[00:00]** Salve dezas, beleza? Continuamos a nossa saga aqui no nosso CodeFreaks, nosso time do catálogo. Vamos falar agora sobre tratamento de erros. Nós não tomamos nenhuma política ali na aplicação, nós recebemos as mensagens, se aconteceu um erro de validação, se aconteceu algum outro erro, como que eu vou lidar com a mensagem, se eu vou reprocessar ela, se eu não vou, se eu não vou, o que vai acontecer com essa mensagem, então, nós vamos discutir isso exatamente nessa aula, tá? Então, vamos aqui para o browser, vamos fazer uma simulação, que eu tenho uma fila com as várias mensagens que vão chegando, e essa fila foi lida aqui por um consumidor, e eu não fiz o ECHE dessa mensagem, então, a gente acabaria aqui tendo duas opções, eu posso fazer um NEC REQUIE, que ele vai pegar essa mensagem aqui e vai reenfileirá-la de novo, nesse M, ele vai ser reenfileirado, ou eu posso fazer um NEC REJECT, que aí esse M aqui iria sumir, o ReptiumQ vai acabar descartando ele, então, eu rejeitei e falei para o ReptiumQ não armazenar mais a mensagem, tá?

**[01:34]** O REJECT com NEC até seria uma forma de trabalhar com mensagens que não têm, de fato, a condição de eu processar, a gente tem que dividir duas categorias de erros, a gente pode colocar assim, duas categorias de erros que vão acontecer aqui com os nossos consumidores, o primeiro deles são erros reprocessáveis, e erros não reprocessáveis.

**[02:25]** Vou colocar um exemplo disso aqui, erros reprocessáveis, aconteceu um problema do meu MySQL estar fora do ar, aconteceu um erro no NEST, alguma coisa ali estranha, que não tem nada a ver com os nossos casos de uso, isso aqui são erros que podem acontecer, a questão é que vão acontecer erros, não é se vão. Então, eu posso reprocessar essa mensagem e aí nós temos algumas estratégias para poder fazer esse reprocessamento. Agora, nós temos tipos de erros que não são reprocessáveis, por exemplo, aconteceu um erro de validação dos dados, estou fazendo um input para o caso de uso, não tem nada para poder fazer, essa mensagem não é recuperável, vou ter que gerar uma mensagem de novo, vou consertar aquela mensagem existente ali.

**[03:29]** A gente pode ter qual o erro mais que seria? Pode ser que aconteça algum erro de negócio, regra de negócio, também que não seja reprocessável, por algum motivo chegou ali no meu caso de uso, não vai acontecer, nem se eu forçar a barra, se eu voltar a reprocessar, vai acontecer o mesmo erro. Então, nós temos essas duas categorias, nós temos que saber dividir essas duas categorias no nosso projeto. Então, vamos conversar aqui primeiro sobre os erros reprocessáveis.

**[04:15]** Tem essa alternativa do NEC Requeue, eu posso negar, ele vai reinfileirar, mas dependendo do contexto, isso pode não ser muito legal, porque não adianta nada você reinfileirar, sendo que o seu consumidor, alguns milésimos de segundo, instantaneamente, vai consumir aquela mensagem ali e vai lançar o mesmo erro, se o MySQL está fora, vamos supor que demore uns 5 minutos para poder voltar, estaria consumindo recursos necessários, como é o framework, estou utilizando rede, estou utilizando memória, CPU e tudo mais. Então, essa estratégia de Requeue, para o nosso caso, não seria interessante, a questão é que existem vários tipos de estratégias.

**[05:04]** Essa aqui é uma delas, que é bem simples, é só fazer a negação com Requeue, ele reinfileira. A comunidade sempre utilizou uma estratégia chamada de Dead Letter Queue, isso aqui é um conceito que é aplicado entre as mensagerias, é muito comum, a gente precisa aprender esse cara, que vai ser o seguinte. Vamos simular aqui como seria esse processo. A gente vai ter a fila normal, nós vamos ter uma fila que a gente chama de fila morta, então, Dead Queue. Vai ficar claro o motivo, o porquê desse nome.

**[05:52]** Então, na configuração dessa fila comum, nós vamos acabar fazendo como se fosse um bind, com uma Exchange morta. Então, vamos supor que a gente tenha aqui uma Exchange, uma Dead Exchange. Ela está presente aqui, e ela está ligada com essa fila morta. Mas ela está ligada com essa fila aqui também. Então, o ReptMQ permite que quando eu tenha uma ligação com uma Exchange morta, e eu faço um NEC REJECT, que a mensagem vai sumir da minha fila, mas aí o ReptMQ automaticamente pega e manda ela para a Exchange, a Exchange vai rotear ela para a minha fila morta.

**[06:52]** Para a minha fila morta. Então, aqui nessa fila morta, nós conseguimos aplicar um delay, permitindo que ela volte para a fila original depois de um tempo. Então, vamos supor que eu coloquei aqui, sei lá, 20 segundos, ou o que seja, tem como a gente trabalhar com vários tipos de políticas. Então, ela vem vindo aqui para a sua fila morta, mas o conceito de fila morta é justamente quando a gente está tentando trabalhar ali com aquela mensagem, e não há o que fazer mais, e eu coloco aquela mensagem ali na zona morta, que depois a gente vai fazer a auditoria, vai ver o que aconteceu, e aí vai tentar não reprocessar aquela mensagem, mas rastrear ali de onde ela foi gerada, tentar regerar de novo aquele evento para que ele seja processado.

**[07:56]** Mas olha só que voltona que acaba acontecendo. Eu não sou obrigado a republicar de volta, tá? Posso deixá-la na fila morta lá, e aí eu tenho uma outra aplicação, tenho alguma outra coisa que vai me mostrando as mensagens que estão nessa zona morta. Mas a questão é justamente o trampo para poder configurar isso aqui. Na hora que você está configurando a fila ali, você vai passando headers de cá, headers de lá, e ainda com o risco, porque você quer que ela volte aqui para a fila original, você tem o risco da sua fila ter mudado o nome, e aí ela vai mandar para a fila original, ela não existe mais, e aí ela fica presa, e aí você tem que gerenciar essas mensagens de outras formas.

**[08:46]** Isso aí é a Dead Letter Queue, essas mensagens aí nessa zona morta, que a gente não tem nada para poder fazer com essas mensagens. Mas o Wrapped MQ tem um plugin que já tem um tempo que ele está habilitado, tem muitas pessoas até que não conhecem, não é um comportamento padrão, você precisa instalar ele na ferramenta, que torna esse processo aqui de remandar a mensagem de volta bem mais simples. A gente tem esse processo aqui de Dead Letter Queue. Vamos deixar aqui. Eu vou copiar essa partezinha e vou mandar aqui para baixo. Nós vamos ter um plugin, você pode ter plugins ali para mudar o comportamento do Wrapped MQ, você pode fazer um plugin e colocar lá dentro dele para poder fazer qualquer coisa.

**[09:36]** Nós temos o plugin de retry. Tá. Então, na hora que eu vou processar aqui a mensagem, eu tenho... Vou colocar aqui. Processei com erro. Tá. E é um erro que eu quero me recuperar, então não preciso dessa paracenária toda aqui. Aí nós vamos ter uma Exchange, que a gente vai chamar ela de Delete Exchange.

**[10:30]** Vai ser uma Exchange que vai atrasar a entrega da mensagem. Então, quando a nossa aplicação vê que é um erro recuperável, nós vamos republicar essa mensagem. Eu vou fazer um hack aqui para o Wrapped MQ de forma convencional. Então, vamos fazer aqui. Um hack. Aí eu pego essa mensagem e publico ela nessa Delete Exchange. E aí eu falo assim para ela que o tempo de delay para ela chegar na fila original vai ser X segundos.

**[11:15]** Então, vamos supor que eu coloquei aqui 20 segundos, ela vai vai chegar aqui daí 20 segundos. Então, eu tenho esse atraso. E aqui, esse tempo, ele é muito mais flexível do que a Dead Letter. Eu consigo criar aí um algoritmo progressivo. Agora estou processando com 20. Da próxima vez vai ser 20 vezes um fator. Enfim, isso aqui se torna bem mais fácil. E aqui também eu consigo ter um controle de quantas vezes ela está sendo republicada até tomar uma decisão também. Depois de algumas vezes, nós não vamos continuar processando essa mensagem novamente. Aí, qual que seria a alternativa?

**[12:00]** Aí vem eu passo um Reject NEC e o Reject para ela cair para a Dead Letter. Pronto. Então, esse é o nosso objetivo aqui. Nós vamos implementar um retry com algumas tentativas. E depois, se não der, a gente vai jogar lá para a fila morta. Vai ser isso. Então, nós vamos usar essa estratégia aqui e ter uma Dead Letter configurada também. Apesar que só para poder ponderar a questão da Dead Letter, eu consigo também saber quantas vezes ela está repassando aqui na fila original.

**[12:49]** Então, essa questão aqui do retry vem para poder simplificar e deixar a Dead Letter para outras questões. Eu tenho a vantagem de usar a Dead Letter que uma vez que ela está aqui no Exchange morta, ela pode ser republicada em várias filas. Eu tenho muito mais recursos. A questão do retry vai ser justamente uma Exchange que eu consigo atrasar a entrega desse cara. Mas a questão é que existem várias formas de lidar com esses erros. Não existe uma forma batida em pedra. O ponto é que eu tenho que saber que existem erros reprocessáveis e não reprocessáveis. E mesmo assim, os reprocessáveis têm um limite também que eu vou reprocessar. Aí, esse erro vai acabar sendo não reprocessável.

**[13:37]** No final dos contos, eu jogo lá para a fila morta. Mas enquanto eu estiver reprocessando ali, ela vai voltando aqui para a minha fila original. Aí, esses erros não reprocessáveis, de cara, a gente já faz o reject e joga para a fila morta. E depois em uma auditoria, alguma coisa, a gente vai e entende o que está acontecendo. Isso aqui já vai ser padrão para a nossa configuração. Então, essa aqui é a nossa estratégia, os conceitos que a gente vai ver aqui, tudo implementado, a gente vai implementar ali na mãozinha com o NestJS. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Dicas sobre testes nos consumidores](../m26-rabbitmq/f344-m26-a19-dicas-sobre-testes-nos-consumidores.md) · [Usando filter para capturar erros dos consumidores](../m26-rabbitmq/f344-m26-a21-usando-filter-para-capturar-erros-dos-consumidores.md) →
