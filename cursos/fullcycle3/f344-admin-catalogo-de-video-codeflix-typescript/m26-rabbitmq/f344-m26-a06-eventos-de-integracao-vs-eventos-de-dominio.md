---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 6
titulo: "Eventos de integração vs eventos de domínio"
duracao: "13:54"
status: transcrita
conteudo_id: 12179
video_id: "af7ae6aa-b824-4152-83e3-e6763b506d10"
temas: []
---

# Eventos de integração vs eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Teste serviço de publicação de mensagens](../m26-rabbitmq/f344-m26-a05-teste-servico-de-publicacao-de-mensagens.md) · [Disparando eventos de integração](../m26-rabbitmq/f344-m26-a07-disparando-eventos-de-integracao.md) →

## Transcrição

**[00:00]** Sabe das belezas? Conte a nossa saga aqui no nosso CodeFlix, nosso time do catálogo. Agora que nós já temos o nosso serviço de publicação, poxa, é só publicar os nossos eventos de domínio com a estrutura que a gente tem e nós já vamos ser felizes. Só que não. Por quê? Se a gente utilizar aquele render, aquele ouvinte lá que vai capturar o evento quando um upload de um arquivo audiovisual acontece, aquele ouvinte está sendo executado antes do commit do unit of work. E se o caso der errado, a gente estaria publicando um evento no ReptMQ para outro microserviço, executar sendo que alguma coisa der errado.

**[00:47]** Então, está completamente inconsistente a nossa operação. Nós só podemos publicar esses eventos no ReptMQ depois que as nossas operações de negócio deram 100% corretas. Elas aconteceram 100% corretas. E aí, como que a gente vai trabalhar com isso? Vamos aqui para o VS Code para poder deixar isso bem claro. Esse seria um erro, um lindo erro. Agora que a gente tem essa infraestrutura, eu poderia chegar aqui e recebo o meu... Message Broker aqui. Tudo bonitinho, faço a publicação ali. Mas lá no App Service, toda a questão de publicação dos eventos dos agregados para atingir os ouvintes ainda está antes aqui.

**[01:40]** Eu só posso publicar no ReptMQ depois do commit, que eu sei que deu certo. Então, isso funciona. Então, isso funciona para qualquer evento de domínio que nós temos. Mas, então, o que nós vamos fazer? Nós vamos trabalhar com um conceito. Inclusive, esse conceito até não é algo que está estritamente no Domain Drawing Design, mas é uma separação entre os tipos de eventos que nós temos na nossa aplicação com esse domínio mais rico. Nós temos os eventos de domínio que são gerados pelos agregados.

**[02:32]** Nós vamos ter os eventos de integração que vão ser desencadeados pelos eventos de domínio, mas eles vão ser desencadeados no momento que eu já tenha aquela regra de negócio ali que foi totalmente executada. Qualquer problema que aconteceu, mesmo que eu tenha eventos gerados, não vai desencadear nesses eventos de integração. A questão é essa. E esses eventos de integração vão ser importantes porque nós vamos delimitar dados mais próximos do que a gente quer que seja enviado lá para o outro subdomínio. Porque quando a gente tem eventos de integração, nós queremos que outros subdomínios recebam esses eventos, enquanto os eventos de domínio vão ficar dentro do contexto do nosso subdomínio.

**[03:34]** Então, eventos de integração que acabam indo para o ReptMQ, para a placa gráfica ou para as ferramentas de mensagem, de qualquer forma que a gente quer notificar no final das contas. Então, vamos fazer o seguinte aqui. Nós temos um domênio Event Interface. Nós vamos criar uma interface para poder ficar fácil a delimitação desse evento de integração. Então, eu vou colocar assim, IIntegrationEvent. E aqui dentro vamos colocar que a gente quer notificar alguém sobre esse evento que aconteceu. Poxa, eu tenho o EventVersion também. Isso seria importante. A data que ele ocorreu.

**[04:22]** O payload do evento. E aqui observe como a gente está querendo enviar essa informação. Eu estou querendo, como se fosse criar um pacote que pode ser usado para qualquer tipo de meio de comunicação. O payload pode ser o evento de domínio inteiro, como pode ser alguns pedaços só que a gente quer enviar, ou pode ser até mais pedaços. Então, como eu não sei, eu vou colocar um T e um generic para ele. E vou colocar um N, que eu não sou obrigado a colocar aqui o tipo para não burocratizar esse cara. E eu posso colocar também o nome do evento. Importante. Porque aqui no payload vão ser somente os dados, vai ser um objeto comum ali.

**[05:09]** Então, pronto. Agora, no evento de domínio, o evento de domínio vai ter uma relação de um para um com o evento de integração. Então, eu vou criar aqui na interface um método que vai ser getIntegrationEvent, que vai ser do tipo... Ele devolve ali uma instância do evento de integração. Mas vamos pensar que nem todo evento de domínio eu quero compartilhar com outras aplicações. Então, isso aqui não poderia ser obrigatório, porque senão obrigaria todo evento de domínio ter essa interface, ter esse método. Então, eu posso colocar um método facultativo no TypeScript com a interrogação. Maravilha.

**[05:55]** Então, pegando aqui o caso do nosso VideoAudioMediaReplacedEvent, que nós queremos ter o evento de integração, que nós vamos comunicar lá com o WebTMQ, a gente vai fazer aqui o getIntegrationEvent. O evento de integração eu quero colocar no mesmo arquivo até para poder ficar mais fácil. Então, aqui eu vou chamar ele de VideoAudioMediaUploadedIntegrationEvent.

**[06:42]** Está bom, não é? Ele vai implementar a interface que a gente acabou de criar. Então, os dados dele eu posso colocar em um construtor em que eu recebo o evento de domínio. Que é o logo que está aqui em cima. E nós vamos delimitar aqui as informações. Então, vamos colocar aqui em cima. Eu tenho o nome do evento, tenho o payload, tenho a versão do evento e tenho a data que ele ocorreu. Então, a versão do evento vai ser a mesma versão do evento de domínio.

**[07:30]** A data que ele ocorreu é a mesma que ocorreu o evento de domínio. Aí aqui vem o payload, aí eu poderia colocar aqui... Aí não preciso agregate ID, posso colocar o vídeo ID, que vai ser o aggregateID.id. Poderia colocar qual é a mídia, nós temos quais campos dentro aqui do MediaMediaType. Então, tem o media que vai ser o trailer ou vai ser o vídeo. Mas aí nós temos muitas informações aqui.

**[08:16]** Eu vou colocar um 2JSON nele e o MediaType acaba sendo se é trailer ou se é vídeo. Aqui eu acho que não tem necessidade lá do microserviço receber. A gente vai mexer nisso aqui depois, porque o formato, na verdade, que ele vai acabar recebendo vai ser diferente. Mas aqui eu estou criando um formato mais formal de como que a gente poderia publicar esses eventos de integração de uma forma padronizada que sirva para todo mundo. Então, aqui o próprio nome do evento vai ser o próprio nome da classe. Eu posso colocar um Disconstructor.name, que eu pego o nome da própria classe aqui.

**[09:08]** Então, na verdade, a gente vai devolver esse carinha aqui debaixo, fazendo um nil nele, passando o próprio evento de domínio como referência para poder ser criado. Então, a gente tem essa relação. E quando eu quiser pegar esse evento de integração, eu já chamo esse método e tem todos os dados ali. Beleza. Então, pessoal, olha que interessante agora. A gente tem esse evento de integração, mas e esse nosso Listener aqui?

**[09:55]** Se esse Listener ficar ligado ao evento de domínio, ele vai ser executado antes do commit. E o objetivo é para consolidar a minha regra de negócio que acabou ficando diluída para o meu ouvinte. Se eu quero lidar com esse processamento após a regra de negócio acontecer, então, na verdade, aqui, se eu quero publicar, eu vou me ligar com o evento de integração. Então, na verdade, aqui o que eu recebo vai ser o evento de integração. Aqui eu tiro isso aqui.

**[10:42]** E aí vem uma mudança, porque eu tenho aqui o meu handler para o evento de domínio. Isso aqui não está lidando com o evento de domínio. Eu tenho que agora ter um outro contrato para os handlers que vão lidar com os eventos de integração. Então, vamos lá para o nosso arquivo que está na camada de aplicação do Shared. Eu tenho o ouvinte para o evento de domínio, mas agora eu vou ter o handler que vai ser o IIntegrationEventHandler, que vai ser a mesma coisa, mas a diferença é que o método handle recebe um evento de domínio, qualquer que seja ele.

**[11:37]** Show de bola. Então, agora o meu publicheck é um ouvinte de eventos de integração. E ele está cheiando comigo exatamente por quê ainda. Eu tenho aqui... Esse cara aqui não é o IntegrationEvent? Tem algum erro nele? Não. No princípio, são quatro campos. Os quatro campos estão aqui. Tem alguma coisa que está faltando. Está falando que o nosso evento não tem essas informações, mas ele tem.

**[12:32]** Eu tinha colocado que o evento receberia o próprio IIntegrationEventHandler. A gente recebe o IIntegrationEvent. Então, agora está certo que o IIntegrationEvent recebe o próprio IIntegrationEventHandler. Então, agora está certo que o IIntegrationEvent recebe o próprio IIntegrationEventHandler. A gente recebe o IIntegrationEvent. Então, agora está certinho aqui. Mas, claro, que essa mudança aqui não vai ter nenhum efeito. Esse evento de integração não está sendo publicado. O nosso domain Event Mediator não faz nenhuma publicação de evento de integração. Vai ser essa a funcionalidade que a gente vai ter que habilitar aqui e também nós vamos ter que...

**[13:19]** Porque eu não posso mudar esse método publish. Nós vamos ter que publicar depois do commit. Então, a nossa base já está criada. Espero que isso tenha ficado claro. Cuidado para você não fazer publicações... Fazer essas... negociações externas. Enquanto ainda você não tem garantia que a sua regra de negócios está 100% executada e correta. Então, pessoal, vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Teste serviço de publicação de mensagens](../m26-rabbitmq/f344-m26-a05-teste-servico-de-publicacao-de-mensagens.md) · [Disparando eventos de integração](../m26-rabbitmq/f344-m26-a07-disparando-eventos-de-integracao.md) →
