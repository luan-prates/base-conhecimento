---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Events"
aula: 7
titulo: "Disparando eventos"
duracao: "12:14"
status: transcrita
conteudo_id: 7810
video_id: "c3bc515a-e6ba-4e34-a21c-23f9cd5f98b4"
temas: []
---

# Disparando eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Events](f319-m09-domain-events.md)

← [Desregistrando eventos](../m09-domain-events/f319-m09-a06-desregistrando-eventos.md) · [Exemplo de implementação](../m09-domain-events/f319-m09-a08-exemplo-de-implementacao.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente conseguiu registrar, desregistrar os nossos eventos e agora chegou a hora da verdade para a gente conseguir realmente realizar uma notificação, ou seja, a gente notifica quando um evento acontece, quando o evento acontecer a gente vai pegar os nossos handlers e a gente vai pegar os handlers desse evento e vai executar o nosso método handle, legal? Então esse que é o nosso objetivo. Vamos definir então aqui os nossos testes, acho que o teste é o mais importante aqui nesse momento, porque se a gente conseguir definir como que a gente quer a nossa interface, tudo vai ficar mais fácil. Então, should notify all event handlers, ele já até sugeriu aqui para mim, vamos ver aqui que o autopilot trouxe aqui para gente ver. Nossa, vamos ver o que esse cara trouxe aqui. Vamos lá, criei o meu event dispatcher, criei o meu event handler, registrei o meu event handler e verifiquei se esse meu event handler está registrado.

**[01:09]** Aí o que eu vou fazer? Eu vou fazer uma notificação e aqui que ele fez besteira, aqui que está a notificação, porque aqui eu tenho que passar o meu no final das contas. Na realidade eu posso passar dessa forma sim, mas é um pouquinho diferente da forma como a gente está pensando. Quando a gente notifica, quando a gente faz a notificação, a gente passa o evento aqui dentro. Esse que é o nosso grande ponto, aqui a gente passa o nosso evento. Então eu vou criar aqui, vou criar um const productCreatedEvent, que é igual a new productCreatedEvent. Legal? Então acho que esse aqui que é o grande ponto, aqui que é importante. Por que ele está me reclamando? Porque eu tenho que passar os dados do evento aqui para esse cara, os dados do evento aqui para ele. Eu poderia passar a data, ele vai criar automático, mas eu poderia setar a data, mas eu vou deixar a data automática mesmo, tá certo essa interface. E aqui eu vou passar no final das contas os dados que eu criei. Então nesse meu caso aqui, eu poderia passar como dado, aqui por exemplo, o nome do produto, a descrição do produto, o preço do produto, por exemplo. Então esses são os dados

**[02:50]** para eu dizer que o produto foi criado. E agora, aqui que é o grande ponto galera, aqui eu vou criar o meu evento, legal? Então o meu eventDispatcher vai notificar que o meu produto foi criado, aqui que está o nome do meu camarada aqui, legal? E agora o que eu vou querer verificar no final das contas? Agora a gente vai fazer o seguinte, e agora que eu preciso que você entenda o que eu tô tentando fazer, tá? Vamos pensar qual que é o nosso efeito colateral quando a gente dá um notify no ProductCreateEvent. O nosso efeito colateral aqui, é que quando a gente fizer essa notificação, esse eventHandler vai ter que executar o método handle, né? Eu vou até escrever aqui ó, quando o notify for executado, o sendEmailWhenProductIsCreatedHandler.handle deve ser chamado.

**[04:07]** Até nisso meu copilot ajudou. Como que eu sei que esse cara aqui vai ser chamado aqui no meu teste? E que a gente tem que se ligar como que a gente pode fazer isso no nosso teste? O Jest, ele tem algo muito simples para fazer isso aqui galera. O que que eu posso fazer? Eu posso criar algo aqui no Jest chamado de Spy. O Spy é o cara que fica espiando, né? Ele fica verificando realmente o que aconteceu com aquele cara. Então o que que eu vou fazer? Eu vou criar aqui um const SpyEventHandler que vai ser um Jest.SpyOnEventHandler.handle. Olha só que legal galera! O que que eu tô falando aqui pro Jest? Olha só, meu amigo fica espiando se esse eventHandler executa esse método handle.

**[05:07]** Basicamente é isso que eu tô falando aqui pra ele. Legal? E agora aqui no meu expect, o que que eu vou fazer? Eu vou dar um expect, tá? SpyEventHandler.toHaveBeCalled, ou seja, que ele foi chamado. Então o que que eu sei? Que quando esse cara notificar, eu sei que esse handle vai ter que ser chamado. Então eu verifico se ele foi chamado aqui, porque esse meu Spy, ele fica verificando o comportamento desse cara. Então esse cara vai ver se ele foi chamado ou não. Basicamente é isso, tá? O que que acontece agora galera? Se eu rodar aqui, nada vai acontecer, vai dar um erro, porque ele não vai ter chamado o handle. Então vai falhar o nosso teste, tá? Então o que que acontece? Ele estava esperando esse cara chamar e não chamou nenhuma vez. Então no final das contas, deu ruim, né?

**[06:15]** Então o que que eu vou fazer aqui? Eu vou fazer a implementação para que quando esse notify for executado recebendo esse evento, o meu event handler com a função handle seja chamado, legal? Então o que que eu vou fazer? Eu vou aqui no meu... cadê o meu dispatcher? Cadê? EventDispatcher tá aqui. Vamos implementar esse nosso notify agora aqui, tá? E não tem nada de diferente nesse notify, na realidade ele é bem simples, tá? A gente vai pegar o nome do evento, baseado no nome da nossa classe, por exemplo. A gente vai verificar se esse evento existe e se ele existir, a gente vai fazer um for int e para cada evento nesse for int, a gente vai executar a função handle com o nosso evento lá dentro, tá?

**[07:12]** Então vamos lá, galera. Eu vou fazer um const eventName é igual a event.constructor.name, ou seja, eu tô pegando o nome do evento baseado no nome da minha classe e eu vou verificar se existe o índice. If this event handler's name... olha aqui, galera, o nosso Autopilot tá adivinhando o que a gente tá querendo. Então vamos lá. If this event handler.eventName, quer dizer, existe algum evento já registrado com esse nome? Se existir, o que eu quero que você faça? Eu quero que você faça um for int para cada um desses eventos, que vai ser o meu event handler, e vai executar eventHandler.handleEvent, ou seja, basicamente ele vai pegar e vai verificar se esse evento existe. Se existir, ele vai pegar todos os handlers que eles têm guardado e vai dar um handleEvent aqui pra gente. Basicamente é isso. Vamos executar aqui pra ver se essa parada funciona.

**[08:23]** Então vou dar um run aqui. Vamos ver se ele executa o nosso ponto handle, esse nosso event handler. Ele tem que executar. Executou! Inclusive, olha o nosso console.log, sendingEmailTo, porque no final das contas ele executou o nosso handler. E quando ele executou, a gente teve esse camarada aqui. Cadê o nosso camarada aqui? Esse é o nosso handler, né? SendingEmailTo. Então, para nós resumirmos novamente aqui, galera, e não ficar nenhuma sombra de dúvidas referente ao que esse cara faz. Então a gente recebe o evento. A gente pega o nome do evento baseado no nome da classe.

**[09:26]** Aí a gente verifica se existe algum evento registrado com esse nome. Se existir algum evento registrado com esse nome, pra cada um desses itens desse evento, a gente sabe que foi armazenado um event handler. Pra cada um desses event handlers, ele vai executar o handle do event handler passando o evento aqui no construtor. Wesley, como que eu sei que tem um método handle? Porque todos os event handlers implementam essa interface e essa interface garante que todo mundo tem esse método handle. Se ele não tiver o método handle, quer dizer que ele não segue a interface, então ele nem poderia estar sendo usado naquele lugar.

**[10:15]** Então agora, galera, basicamente eu tenho pra registrar o meu evento, eu tenho pra desregistrar, desregistrar todos e notificar. E agora em qualquer lugar do meu projeto, basta eu criar o evento, falar quais dados eu quero trazer com esse evento, registrar, notificar e todo mundo que tiver interesse nesse cara ali, vai receber essa minha informação. Como? Através do handler que vai executar alguma operação. Então, por exemplo, nesse cara aqui, esse sending poderia ser enviando para o RabbitMQ, por exemplo. E ele está mandando para o RabbitMQ, poderia enviando um e-mail, poderia ser um monte de coisa aqui pra gente, tá?

**[11:08]** Então, eu posso ter quantos handlers eu quiser e o mais louco de tudo é que agora eu não preciso mais, por exemplo, se eu crio um service, fazer o seguinte, crio o produto, manda e-mail, faz isso, faz aquilo, tudo no service. Não, eu simplesmente crio o produto, na hora que eu crio o meu produto, eu só disparo o evento e daí sim, tudo que tiver em relação a isso vai me ajudar. Fora que eu evito ficar mexendo numa classe que foi criada, ou seja, as classes estão fechadas para alteração, mas abertas para extensão. Entre assim, não tem muito a ver com esse sólido, mas o grande ponto é que eu não preciso ficar mais modificando essa classe. Basta criar novas classes de handler e que tudo vai estar funcionando, beleza?

**[11:55]** Então, espero que você tenha entendido essa pegada aqui, que a gente está trabalhando com os Domain Events, espero que tenha ficado claro. Foi bom ter implementado um do zero, recomendo que você o faça, inclusive, aqui também. Maravilha? Um grande abraço pra você, tudo de bom e até o nosso próximo vídeo.

---

← [Desregistrando eventos](../m09-domain-events/f319-m09-a06-desregistrando-eventos.md) · [Exemplo de implementação](../m09-domain-events/f319-m09-a08-exemplo-de-implementacao.md) →
