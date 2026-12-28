---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 7
titulo: "Disparando eventos de integração"
duracao: "15:22"
status: transcrita
conteudo_id: 12180
video_id: "27b64b49-a3a5-4713-9ce4-dedb1a4fce76"
temas: []
---

# Disparando eventos de integração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Eventos de integração vs eventos de domínio](../m26-rabbitmq/f344-m26-a06-eventos-de-integracao-vs-eventos-de-dominio.md) · [Criando modulo Nest personalizado para RabbitMQ](../m26-rabbitmq/f344-m26-a08-criando-modulo-nest-personalizado-para-rabbitmq.md) →

## Transcrição

**[00:00]** Salve-das-belezas. Continuamos aqui no nosso CodeFlix, nosso admin do catálogo. Na última aula, nós criamos um evento de integração ali, vimos a diferença entre o conceito de evento de domínio e evento de integração. Na verdade, o conceito é bem simples, só para a gente poder refrescar a memória. O evento de integração é desencadeado pelo evento de domínio, mas o evento de integração, ele acontece, ele é disparado após nós termos garantia que a nossa regra de negócios está 100% correta. Ou seja, executou tudo bonitinho, os handlers lá também que acessaram os eventos de domínio, fizeram modificações, banco de dados, qualquer coisa assim. Beleza, tudo ok.

**[00:45]** Agora que foi consolidado tudo, vamos pegar esses eventos de domínio e transformá-los em eventos de integração. Então, nessa aula, nós vamos fazer o disparo desses eventos de integração através dos eventos de domínio para que os ouvintes dos eventos de integração consigam ser... Espera aí que entrou um cisco no meu olho. Para que esses eventos consigam ser acessados por esses handlers e eles podem publicar no WebChemQ. Não significa necessariamente que o evento de integração nós vamos publicar no WebChemQ. Poderia fazer alguma outra coisa também que não necessariamente teria que estar ali na minha regra de negócio.

**[01:32]** E não significa também que esses eventos de integração eu não possa reprocessá-los. A gente pode reprocessá-los assim como a gente pode reprocessar inclusive os eventos de domínio também. Mas a questão é que o evento de integração, a ideia é que eu estou gerando ele para que eu comunique um sistema externo. O objetivo restrito desse cara é justamente esse. E a gente vai publicar esses caras no WebChemQ. Então, bora aqui para o nosso VS Code. Primeiramente, o nosso domênio é Event Mediator. Nós vamos ter um novo método para fazer a publicação desses eventos de integração. Então, eu vou chamar aqui um async publish. Eu vou colocar integration events.

**[02:25]** Deixar bem claro o que eu estou fazendo. Eu passo o agregado e o copilot está afiadinho, mas não é exatamente isso que eu quero, não. Aqui, eu vou pegar cada evento do agregado em questão. Então, a gente pega... Aqui, eu não estou preocupado com os eventos, se o evento já foi publicado ou não, porque ele vai ser republicado. Quer dizer, na verdade, a gente não vai republicar o evento de domínio, mas aqui não importa se ele já foi publicado ou não. Eu só quero ter acesso à minha coleção de eventos.

**[03:14]** Então, aqui eu só pego o evento. Aqui em cima, a gente está vendo se ele foi publicado, para ele não ser republicado. Isso aqui vai acontecer apenas uma vez, então, não tem nenhum perigo. A primeira coisa que eu quero fazer é acessar o meu evento getIntegrationEvent. Lembrando que essa interface, no nosso contrato, ela prevê que isso aqui não é obrigatório. Ou isso aqui pode não existir dentro do meu evento de domínio. Então, eu vou fazer a chamada com a interrogação ponto... Abre e fecha parênteses. Isso vai fazer com que, na hora que o TypeScript compile para JavaScript, ele vai acabar colocando operação lógica, e ele só vai executar se isso aqui existir.

**[04:02]** Então, não precisa ficar fazendo if, se o método existe ou não. Então, isso aqui é muito bom para tornar o nosso código melhor. Então, eu pego aqui o meu evento de integração. Meu integrationEvent. Beleza. Se eu não tiver evento de integração, então, continue verificando outros eventos. Caso contrário, nós vamos chamar o event emitter. Eu vou fazer um emitAsync, passando o meu integrationEvent ponto constructor. ponto name. A mesma coisa que a gente fez aqui em cima. constructor.name. E, no segundo parâmetro, o evento de integração, porque a gente já acabou gerando ele.

**[04:52]** Então, é bom a gente gerar esse evento de integração entre os próprios eventos, não ficar fazendo nada aqui, porque já fica fácil. Mas também, se eu quisesse gerar o evento de integração aqui, ou quisesse até ter um mapeador para poder fazer a conversão de evento de domínio para um evento de integração, tudo bem. O que eu tenho que fazer aqui é um await, porque isso aqui vai ser sempre executado ali, provavelmente, com a promessa. Então, tem que ser de forma assíncrona também. Então, ótimo. Agora, a mudança, para poder fechar aqui o nosso arco, vai ser exatamente no nosso application service. Porque depois que aconteceu o nosso commit, que nós vamos, de fato, fazer a publicação.

**[05:46]** Então, depois do commit, mais uma vez, a gente vai percorrer os agregados, chamo o meu mediator e publico os meus eventos aqui com await. Pronto. Tá. A questão é que, vamos supor que a minha publicação dos eventos de integração não aconteça e tudo mais, a minha regra de negócio foi executada corretamente. Aí, a forma que eu vou lidar com o reprocessamento disso envolve já outras questões, mas não impacta mais no processamento da minha regra de negócio. Não posso fazer essa confusão, porque senão a gente vai criar uma salada aqui na nossa aplicação.

**[06:36]** Agora, seria interessante também que a gente tivesse... um teste, né? Quando a gente faz aqui o start, o finish. Aqui no finish, poderia criar aqui um spy para a publicação dos eventos de integração. Colocar assim, publish, integration events, spy. Aí, eu quero pegar o método do domínio evento mediator. Aí, no final das contas aqui, eu quero ver se ele foi chamado com o agregado.

**[07:28]** Olha só, já deu certo a minha extensão. Eu não reiniciei o meu VS Code ainda. Deu errado ali, show de bola. Daqui para baixo, a gente não tem que verificar mais o publish, porque a gente já fez com finish. Então, esse teste aqui é importante, né? Para verificar de fato se ele foi chamado com o agregado bonitinho. Maravilha. Agora, no caso do nosso... A gente fez teste para o mediator. Fizemos um testezinho aqui para ele. Não fizemos? Tá. Aí, vamos pensar aqui em uma alternativa. Uma...

**[08:16]** Vou fazer um it. I should publish integration event. Eu posso registrar um evento de integração. É agora que o problema é que tem que ser um evento de integração. Então, colocar aqui stub integration event, implement, implement. Integration event. Aí, eu posso ter aqui... Tenho payload, eu tenho que passar aqui... Vamos passar o evento ali de cima, que é assim que a gente está trabalhando, né? O stub event. E aí...

**[09:06]** A data que ocorreu vai ser a mesma data do evento. A versão vai ser a mesma. E aí, eu coloco aqui o payload. Tem que ter aqui... O payload. Pode ser o meu próprio evento... De domínio e tem o event name. O event name vai ser o this constructor name e eu coloco ele aqui. Maravilha. Aí, agora, aqui, eu coloco o método do getIntegrationEvent, que eu retorno exatamente esse carinha aqui.

**[09:53]** A gente faz um return new do próprio integration event. Então, quando eu passar a publicação... Aqui do meu agregado... A gente está recebendo aqui, na verdade, eu quero me registrar para poder capturar o meu evento de integração. Então, aqui, eu recebo o evento de integração. E aí, eu coloco aqui, o meu evento de integração. Então, aqui, eu recebo o evento de integração. O que nós vamos fazer são as aferções. Colocar aqui o expect.

**[10:44]** Eu tenho o event name, que vai ser o próprio nome da classe. O expect event version vai ser igual a 1. A data que ocorreu vai ser aqui o date. Não tenho necessidade de fazer um teste com a data. Desde que ele seja lá a data. Está ótimo. Beleza, eu vou fechar aqui o meu teste. Então, vamos ver aqui o que aconteceu. Na verdade, agora eu tenho mais de uma sessão. São quatro, então, tenho que colocar quatro sessões aqui. Passou. Então, quando eu publicar o evento de integração...

**[11:36]** Ele vai ter que disparar o meu ouvinte. Então, aqui eu consegui avaliar isso. Mas eu poderia ter um teste também em que ele não publica... Estou gerando o evento... O evento é gerado aqui, né? Eu poderia também ter um teste, que seria interessante, dele não publicar a integration event. Se eu fizer o registro aqui...

**[12:35]** A gente poderia, antes de fazer aqui a publicação, eu poderia pegar o aggregate. Nós temos os eventos. Se eu fizer um array from ele... Pegar a posição zero... Aí eu poderia pegar aqui o meu método... E falar que ele é igual a undefined, por exemplo.

**[13:27]** Então, quando eu fizesse aqui a publicação do evento de integração, eu quero ver... Passar um spy register do meu mediator. No final das contas, ele não pode ter sido chamado. A ideia é justamente essa. Olha só. Isso aqui é importante, porque ou o meu getIntegrationEvent é undefined, ou ele nem existe... Lá dentro do meu evento de domínio, na hora que eu chamar aqui, o que vai acontecer? Ele tem que continuar, então ele não vai emitir... Na verdade, não há nenhum register.

**[14:13]** O meu teste está errado. Ele não tem que fazer um emitAsync. Então, aqui seria... O meu evento emitter emitAsync. Não pode ter sido chamado. Bom, pelo menos passou. A ideia é justamente essa. Então, ele tem que ter caído aqui no continue, e não vai executar esse método. E a gente tem, então, a garantia que eventos que não têm eventos de domínio não sejam publicados. Show de bola, pessoal. Então, agora nós temos... uma feature, uma feature bem bacana aqui, né?

**[15:00]** Temos dois tipos de eventos sendo publicados, e agora resta que a gente chegue lá no publish videoMediaReplacedInQueue, que é que agora a gente pode usar o Revit MQ tranquilamente para publicar o nosso evento. Então, vamos continuar nossa saga. É isso aí, e até a próxima.

---

← [Eventos de integração vs eventos de domínio](../m26-rabbitmq/f344-m26-a06-eventos-de-integracao-vs-eventos-de-dominio.md) · [Criando modulo Nest personalizado para RabbitMQ](../m26-rabbitmq/f344-m26-a08-criando-modulo-nest-personalizado-para-rabbitmq.md) →
