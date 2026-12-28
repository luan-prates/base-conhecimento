---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 3
titulo: "Configuracao manunal dos recursos do rabbitmq"
duracao: "08:38"
status: transcrita
conteudo_id: 10071
video_id: "63ab996d-a7fe-4b14-a122-6c6e557101b2"
temas: []
---

# Configuracao manunal dos recursos do rabbitmq

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Rodando rabbitmq com docker](../m27-video-domain-events/f330-m27-a02-rodando-rabbitmq-com-docker.md) · [Incluindo a biblioteca do rabbitmq ao projeto](../m27-video-domain-events/f330-m27-a04-incluindo-a-biblioteca-do-rabbitmq-ao-projeto.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, como eu falei, a gente vai fazer a configuração manual do RabbitMQ. E aí na próxima aula eu vou ensinar pra vocês a como fazer a configuração através do admin do RabbitMQ do Spring, uma configuração programática. A gente vai declarar os bins e ele vai entender e vai criar a infraestrutura pra gente, assim como funciona também com o banco de dados, quando a gente usa o DDL Create, o Update do Hibernate. Nesse a gente vai aprender a fazer manual, que é importantíssimo também a gente saber fazer manualmente, porque normalmente no nosso ambiente de desenvolvimento local, a parte automatizada que entra em jogo. A gente quer usar a parte automática do Spring pra construir isso, pra ganhar agilidade com o desenvolvimento. Toda vez que vier uma pessoa nova no time, ou toda vez que você perder o seu Rabbit, quando você subir a máquina, ele já configure pra gente o RabbitMQ. Mas nos ambientes produtivos e de homologação, por exemplo, nos ambientes cloud mesmo, finais, não é através do Spring que a gente quer fazer. Normalmente será feito manualmente por alguém que cuida do RabbitMQ, ou pelo time de DevOps. Então é importante que você saiba fazer manual. Sem mais delongas, o que a gente vai fazer aqui? Bom, basicamente essa é a estrutura que a gente vai criar. Então vamos criar uma, dentro do nosso broker aqui, dentro do nosso RabbitMQ, a gente vai criar uma Direct Exchange, chamada Video Event.

**[01:46]** Bom, essa Exchange é pra todos os consumidores usarem pra publicar eventos pertinentes aos vídeos, ao agregado de vídeos. Aí a gente vai ter duas filas, então vamos ter a fila de VideoCreatedKiwi e a fila de VideoEncodedKiwi, e cada uma dessas filas vão ter um binding através de uma binding que vai ligar a nossa Exchange. Então, a primeira fila, VideoCreated, a primeira Kiwi VideoCreated, ela vai ter uma binding através da Routing Key chamada VideoCreated, e a segunda Kiwi, que é a VideoEncodedKiwi, vai ter uma binding com a Exchange de Video Events através da Routing Key VideoEncoded. E aí o nosso microserviço, na hora que ele vai publicar uma mensagem para um destinatário, ele fala, bom, eu quero publicar para essa Exchange Video Events com a Routing Key VideoCreated, e ele vai ser redirecionado a VideoCreatedKiwi.

**[02:59]** O outro microserviço, por exemplo, de Encoded, depois que ele finalizar o Encoded, ele vai publicar na VideoExchanging com a Routing Key VideoEncoded, e aí vai vir para VideoEncodedKiwi. Que o nosso microserviço vai consumir. Então, beleza, é isso, né? Então, bora para o hands-on. Vamos começar criando a Exchange. Então, aqui a gente vai na linha de Exchange, a gente tem as Exchanges padrões aqui, a gente vai criar uma nova, e a gente vai chamar de Video.Events. E aí, o tipo Direct, Durable, AutoDelete não, e Internal não. Então, Edge. Beleza, agora a gente vai vir aqui em Kiwis, não temos nenhuma, a gente vai criar as duas filas.

**[03:48]** Então, o tipo clássico mesmo, a gente vai criar a Video.Created.Kiwi, AutoDelete não, Durável sim, beleza. E aí, vamos agora para a próxima, que é Video.Encoded.Kiwi, Durável sim, AutoDelete não, beleza. Agora a gente vai entrar em cada uma dessas filas. É possível fazer aqui através da Exchange também, aqui tem as Bindings que a gente pode adicionar, mas vamos fazer aqui pela própria fila mesmo, ordem fatores não altera o produto, mas vamos aqui, entrei na Video.Created, e ela vai ter uma Exchange, uma Binding, perdão, vamos fechar essas abinhas aqui, aqui tem a abinha de Binding, está vendo?

**[04:41]** Ele já tem uma que é a Binding Default, a gente vai criar uma nova, a partir da Exchange Video.Events, que é a Exchange, através da Routing Key Video.Created e Binding. Então, neste exato momento, a gente já fez esse, já fez esse, já fez esse e já fizemos este. Agora a gente vai para o próximo, que é ir para a segunda fila de Encoded, aqui no Exchange é Video.Events, e a Routing Key é Video.Encoded, só isso, Video.Encoded, que vai para Video.Encoded.Query.

**[05:34]** Beleza, Bind criado. Se a gente for lá na Exchange, a gente também consegue entrar na Video.Events, naquele Exchange que a gente criou, se a gente entrar nela e vir até Bindings, a gente vai ver as duas Bindings aqui. Então, neste exato momento, a gente já tem toda essa estrutura aqui criada corretamente. Vamos fazer um teste? Então, se a gente fechar Binding e ir em Publish Message na Exchange, e aí colocar a Routing Key Video.Created, vamos colocar um JSON simples aqui, Video.Underline.IG, e na verdade é dois pontos, 1, 2, 3, 4, 5, 6, 1, 2, 3, 4, 5, 6, beleza.

**[06:30]** Publish Message, então Message Published. Eu vou dar um Close, eu vou abrir aqui a linha de Query, vamos até a Video.Created, mas já dá para ver aqui, está vendo? Total Ready. Vamos até a Video.Created, temos um cara aqui, se a gente der um Get Message aqui, olha quem está aqui, Message 1, que é a nossa mensagem que a gente acabou de publicar. Show de bola. Vou voltar agora, na verdade vou fazer o seguinte, vou dar um Purge, eu vou limpar a fila, QE Purged, a gente vai em QE de novo, já já ele vai refrescar esse cara e vai deixar sem nenhum. Olha lá, pronto, refrescou, apagou tudo.

**[07:16]** Agora a gente vai vir aqui na Exchange novamente, selecionar Video Events, dentro de Publish Message, e vai publicar agora com a Browsing Key Encoded. E aí vamos colocar um atributo a mais aqui, que é Encoded Location, dois pontos, e vamos colocar isso lá, barra temp. Publish Message, Message was Published, se a gente for aqui nas Queues, e der um Refresh, olha lá, Encoded, está com uma mensagem pronta para ser consumida, se a gente vier em Get Message aqui, a gente tem a nossa mensagenzinha aqui, e está bonito.

**[08:03]** Vou dar um Purge também, Purged, voltar para Queues, e aqui simplesmente Overview, então é isso. Configuramos manualmente o nosso RabbitMQ, ele já está pronto para ser usado, mas na próxima aula eu já vou ensinar para vocês a como fazer a configuração manual, e também como fazer a configuração já dos bins que a gente precisa, a gente vai começar com o nosso RendZone, ok? Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Rodando rabbitmq com docker](../m27-video-domain-events/f330-m27-a02-rodando-rabbitmq-com-docker.md) · [Incluindo a biblioteca do rabbitmq ao projeto](../m27-video-domain-events/f330-m27-a04-incluindo-a-biblioteca-do-rabbitmq-ao-projeto.md) →
