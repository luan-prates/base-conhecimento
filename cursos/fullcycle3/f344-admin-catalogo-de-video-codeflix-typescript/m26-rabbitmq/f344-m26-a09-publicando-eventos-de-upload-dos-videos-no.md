---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 9
titulo: "Publicando eventos de upload dos videos no RabbitMQ"
duracao: "17:50"
status: transcrita
conteudo_id: 12182
video_id: "76ce7c89-4cfd-41d8-a642-87b01ec45978"
temas: []
---

# Publicando eventos de upload dos videos no RabbitMQ

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Criando modulo Nest personalizado para RabbitMQ](../m26-rabbitmq/f344-m26-a08-criando-modulo-nest-personalizado-para-rabbitmq.md) · [Corrigido erro de tipagem no evento de integração](../m26-rabbitmq/f344-m26-a10-corrigido-erro-de-tipagem-no-evento-de-integracao.md) →

## Transcrição

**[00:00]** Salve deus, beleza? Continuamos, saímos aqui do nosso CodeFlix, assistindo o catálogo. Agora, depois de fazer todas essas configurações, finalmente, nós vamos conseguir publicar o nosso evento de upload lá no RaptMQ. Na verdade, já está bem fácil. Então, bora já para o VS Code. Então, nós temos aqui o nosso handler que está ligado com o evento de domínio. O evento já está presente aqui. Aí, nós vamos chamar o MessageBroker PublishingEvent. Então, fica fácil, né? Eu não preciso me preocupar com qual routing key que vai ser publicada.

**[00:47]** Isso está configurado por debaixo dos panos. Mas a questão é que quando a gente está publicando aqui o evento, tem que ser um evento de integração. A gente tinha feito lá atrás, só para ir evoluindo e chegar a esse ponto aqui. Tanto que ele deu o erro ali. Pronto. Então, aqui nós temos o evento de integração. Eu acho que, provavelmente, vai quebrar alguma tipagem por eu ter mudado isso. Vou rodar um tsc menos menos no emit. Olha, quebrou em alguns lugares. Então, aqui precisa ser o iIntegrationEvent. Tira esse cara daqui e coloca esse aqui.

**[01:33]** Aonde mais quebrou, o MessageBroker também. Então, aqui vem o evento de integração. Tira aqui. Aonde mais? Aqui nós temos... Deu erro no agregue. Deixa eu rodar de novo isso aqui. Está realmente estranho. Tem o teste. Agora, o teste, nós vamos ter que trabalhar com o evento de integração. Vamos mudar aqui para o IntegrationEvent.

**[02:23]** Aí ele vai exigir aqui que a gente tenha o Payload e o EventName. Então, aqui vamos colocar o Payload com a propriedade pública mesmo, para ele ficar mais fácil. Pode ser qualquer coisa esse Payload aqui. Não importa se ele vai tender a ser sempre um objeto. Então, aqui vai ser uma String. Pode colocar o nome da própria classe. .name. Alinha ele em cima. E agora ele vai dar um errinho aqui.

**[03:10]** Aí a gente vai ter o EventName com o próprio nome ali da classe de cima. Vamos até colocar o nome da classe para ficar mais elegante. A questão do evento é 1, data que ocorreu e o Payload do próprio evento. Então, quando eu estou publicando, a gente muda ali os dados. E restou exatamente o outro também, que tem o teste de integração que a gente mudou e o teste de unidade. Então, aqui vem a mesma coisa, na verdade eu vou copiar esse carinha aqui. Já está pronto, não tem porquê ficar batendo cabeça.

**[04:04]** Aí, ficou de bola. Primeiro eu quero saber se a gente não tem mais nenhum erro. Ficou de bola. Agora vamos rodar pelo menos os testes para ver se está tudo ok. Vamos rodar todos os testes, só para desencargo, e ele aconteceu um erro aqui no controller. Vamos desativar esse teste de controller do fake. Eu vou deixar ele aqui, mas o teste eu não quero. Ele acaba sendo identificado. Não tem sentido nenhum deixar um teste apenas para poder fazer a brincadeira do CropChemical. Todos os testes passaram, não tem nenhum problema, ficou de bola. Então, aqui agora no nosso handler, a gente não pode esquecer do await.

**[04:53]** Isso aqui é essencial. Se você esquecer o await, não tem garantia que essa mensagem vai chegar no WebChemical. Maravilha. Então, a modificação aqui é simples. Agora, vamos fazer aqui o seguinte. Vou fechar tudo isso aqui, matar, execução dos testes, npm run start dev. Nós vamos, então, pegar o endpoint que nós já temos pronto. Eu acredito que a gente deva ter... Não, não tem vídeo, não, porque ele está marcando aqui como azul. Então, vamos criar uma categoria, vamos criar um gênero, vamos criar um Cast Member.

**[05:38]** Agora dá para criar um vídeo. Eu posso fazer o payload do vídeo daqui. Então, o payload do vídeo, ele vai demorar um pouquinho, vai conectar lá no Google Cloud Storage. Está aqui o nosso retorno. E vamos ver... Aqui no WebChemical, não teve nenhuma publicação, exatamente por quê? Porque agora a gente vai pegar aquela parte das configurações dos eventos. A gente vai ter que ter uma fila que está conectada com a mqdirect com essa routing key aqui.

**[06:30]** Então, vamos fazer aqui o seguinte. Estou simulando como se fosse a fila lá do microserviço que vai fazer a codificação. Então, vou colocar assim, microencoder, que vai ser a minha fila. Aí eu chego nela e vou fazer um byte com a mqdirect usando a routing key. Na verdade, a routing key nossa, aqui também tem que fazer uma mudança, porque a gente está lidando aqui com eventos de integração. Então, aqui, na verdade, vai ser o vídeo... Será que a gente não consegue importar esse cara aqui?

**[07:19]** Esse aqui. Então, importa. Ele é lin. Aí... Eu vou usar esse nome aqui. Claro que eu poderia reduzir esse nome. Não precisaria ter, por exemplo, integration event no final. Poderia omitir isso aqui. Aí depende do padrão que a gente está trabalhando. Mas para poder manter aqui fácil da forma que a gente está utilizando, eu vou colocar ele aqui, o nosso evento de integração, que é a routing key. Então, eu vou fazer o byte. Beleza. Então, eu tenho uma fila que está ligada com a minha... Exchange.

**[08:05]** Vamos tentar fazer o payload novamente aqui. Fica de bola. E ele deveria ter publicado. Olha só. Então, vamos pegar aqui a mensagem. Está aqui a versão do evento, a data que ocorreu, o payload, tem lá o ID do vídeo, o mídia, com todas as informações. Allocation, encoded location, com status pendente e qual é o nome do evento que ocorreu. Então, conseguimos fechar esse arco. O que eu poderia ajustar, por exemplo, como eu já expliquei, eu poderia colocar aqui esse nome... O nome daqui continuaria, porque lá o message broke, acabaria encontrando aqui a configuração por esse nome, mas aqui poderia ser qualquer outro nome que eu quisesse.

**[08:59]** Poderia ser o nome já simplificado, colocando string, isso aí é fácil de colocar, desde que seja... Isso aqui é muito bom, que a gente não se esqueça de colocar o nome do evento que ocorreu. Então, eu vou colocar aqui o nome do evento que ocorreu, de colocar, desde que seja... Isso aqui é muito bom, que se você colocar, poderia ser até um nome, num formato de uma rota, vídeo, o payload, usando o RAPTMQ, fica bem interessante usar algo desse tipo aqui. O payload trailer ou vídeo, por exemplo, enfim, aí daria para poder capturar esses eventos. Ah, eu só quero capturar quando é o payload de vídeo ou trailer, teria algum sistema interessado nesse modelo de dados.

**[09:48]** Deixa eu pegar aqui uma configuração que é o formato, na verdade, que a gente vai enviar de fato para o RAPTMQ, que não vai ser esse tão formal assim. Ele vai ser diferente. O microserviço de encoder vai aceitar outro formato. Deixa eu achar ele aqui nas minhas coisas. A gente vai ter aqui, achei. Tá. Então, eu vou deixar essa parte aqui...

**[10:44]** comentada. Como é que eu vou fazer aqui? Para ele não serializar as outras coisas. A gente tem que manter ele como integration event. Mas o que a gente vai ter aqui é o seguinte, nós vamos ter o resource ID, que vai ser exatamente qual que é o ID do vídeo, mas o tipo... do que eu estou tratando, se é o vídeo ou se é o trailer. Então, a gente vai colocar assim, event.aggregateid.id, para pegar lá o UID, aí eu coloco aqui ponto, event media type.

**[11:38]** Então, a gente vai acabar tendo aqui o UID, ponto vídeo ou ponto trailer. Esse ID aqui, ele vai voltar para nós depois que for processado. Então, ele é muito importante, porque a gente vai conseguir encontrar na nossa base qual é o vídeo correlacionado e qual é o tipo do áudio mídia que foi manipulado. E também nós vamos enviar qual que é o file path, o caminho do arquivo, para ele conseguir pegar lá no Google Cloud. Então, aqui a gente consegue pegar do media, ponto URL, ao URL. Então, como isso aqui vai dar um erro, porque eu estou forçando ele sendo integration event, porque a gente está vendo aqui uma forma formal de trabalhar, eu vou colocar um expect error aqui.

**[12:46]** Por enquanto, eu vou deixar sem. E aqui, eu poderia colocar um resource aí que vai ser uma string e o file path que vai ser string. E aqui, this is not a... formal event. E aqui vem um aviso, não tem essa obrigatoriedade de como eu passei isso. Não sou obrigada a trabalhar com esse formato, tendo o payload, etc., que é um formato para a gente poder sempre ter os eventos padronizados.

**[13:40]** Eu sei qual é o tipo do evento, tem ali o payload, versão, porque os eventos estão mudando com o tempo e aí quem consome do outro lado vai acabar sabendo se ele consegue consumir aquele evento ali ou qual é o tipo do consumidor para a versão do evento, enfim. Mas o nosso outro microserviço lá não implementa, a gente está vendo aqui o conceito. Então, está aqui feito e aqui ele vai chear por conta que... ele vai falar que não é do tipo do integration event. Vamos colocar também. Na verdade, ele vai aceitar aqui em cima.

**[14:26]** Pronto. Então, agora ele recarregou aqui, não vai ter mudança nenhuma, só o formato dos dados, que vai ser diferente. Então, vamos fazer aqui um path. Pronto. Então, agora eu tenho que ter duas mensagens na minha fila e eu quero pegar a última mensagem. Na verdade, ele pega sempre a primeira. Deixa eu pegar as duas de uma vez. Então, tem o resource.cid, tem lá o uuid, ponto, qual é o media type, se é vídeo, se é trailer. E o file, o path, que é vídeos, o uuid. Eu acho que tem coisa errada... aqui, porque ele está colocando o raw URL.

**[15:22]** Aqui está o raw location, quando a gente acaba fazendo a construção, eu tenho vídeo, mídia. Aí eu coloco... Ah, não, a gente está colocando... Ah, não, está certo. É isso mesmo. Eu tenho... Ele está com um formato maior. Ah, não, está certo, porque o formato que a gente colocou é o seguinte, tem o vídeo, o uuid, e o URL. Então, eu vou pegar o URL, eu vou pegar o URL, eu vou pegar o URL, eu vou pegar o URL, aí, barra vídeo ou trailer.

**[16:18]** E aí, aqui eu tenho o hash, que vai acabar envolvendo o ID do vídeo. Está vendo que ele pega ali até o 35? Aí, traço um hashzinho.mp4. É o tamanho. É o formato que a gente está utilizando aqui. Aqui eu tenho o new name, que está sendo passado, que eu estou pegando o ID do vídeo, exatamente o formato aqui. Então, está certinho. Nós conseguimos publicar. O microserviço vai ouvir exatamente dessa maneira aqui. E um detalhe importante sobre isso agora é que eu posso ter os meus rendamentos, eu posso ter os meus rendamentos, e um detalhe importante sobre isso agora é que eu posso ter os meus handlers, para ficar bem claro, os meus handlers tanto ouvem um evento de integração ou um evento de domínio.

**[17:19]** Posso ter aqui, talvez eu possa até separar em uma pasta, se eu tiver vários, mas aí a diferença é que o evento de domínio é ouvido ali antes, a gente concretizar a nossa transação para poder processar alguma regra adicional, evento de integração, quando a gente está querendo pegar esse evento aí que já foi totalmente consolidado e fazer a sua publicação ou fazer outras coisas também, pessoal. Show de bola. Então, vamos continuando aqui na nossa saga do Web GMQ, é isso aí e até a próxima.

---

← [Criando modulo Nest personalizado para RabbitMQ](../m26-rabbitmq/f344-m26-a08-criando-modulo-nest-personalizado-para-rabbitmq.md) · [Corrigido erro de tipagem no evento de integração](../m26-rabbitmq/f344-m26-a10-corrigido-erro-de-tipagem-no-evento-de-integracao.md) →
