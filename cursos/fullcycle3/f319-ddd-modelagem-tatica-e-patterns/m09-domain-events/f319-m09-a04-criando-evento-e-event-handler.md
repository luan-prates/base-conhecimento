---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Events"
aula: 4
titulo: "Criando evento e event handler"
duracao: "07:45"
status: transcrita
conteudo_id: 7807
video_id: "3edb5246-f1a4-4009-bb07-5badc5cfe9f5"
temas: []
---

# Criando evento e event handler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Events](f319-m09-domain-events.md)

← [Definindo teste para registrar evento](../m09-domain-events/f319-m09-a03-definindo-teste-para-registrar-evento.md) · [Registrando nosso primeiro evento](../m09-domain-events/f319-m09-a05-registrando-nosso-primeiro-evento.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente já tem o nosso teste aqui, obviamente não vai passar a gente não tem nem esses camaradas aqui, vamos começar a brincar um pouco aqui para a gente começar a trabalhar. Então, a primeira coisa que eu preciso fazer é criar um event dispatcher mesmo, né? Então, eu vou criar aqui um event dispatcher.ts, legal? E meu event dispatcher eu vou colocar export default class, tá? E o nome dessa class aqui eu vou chamar ele de event dispatcher, legal? Então vamos lá, eu vou chamar esse cara aqui de event dispatcher, legal?

**[00:47]** E esse event dispatcher, ele vai implementar o meu event dispatcher interface, legal? E para ele implementar esse interface, ele vai ter vários métodos aqui para ele trabalhar, né? E esses métodos aqui, são aqueles métodos de notify, etc, etc, aqui para a gente, tá? Então, ele vai ter que ter um método de, vamos ver se o camarada trabalha aqui, mas vamos lá, ele tem que ter um método de notify, ele tem que ter um método de register, né?

**[01:34]** Esse cara aqui, qual outro método que ele tem que ter? Unregister, ó, meu copilot está me ajudando, e ele tem que ter o unregister all aqui também para mim, legal? São esses quatro métodos que a gente precisa, tá? O método que a gente vai testar agora é esse nosso register, né? Que é quando a gente vai registrar um novo evento aqui para mim. Agora, o ponto é que aqui, para a gente brincar, eu estou criando um sendEmail when product is created, né? Então o que eu vou fazer? Aqui para deixar essa brincadeira mais legal, dentro de event agora, eu vou criar uma pasta chamada product, e dentro dessa minha pasta product, eu vou criar o nosso evento, né?

**[02:29]** Então eu vou chamar a seguinte, ó, product, opa, o que é aqui? Product created.event.ts, legal? O que esse meu product created ele vai ter? Vamos imaginar a seguinte, então vamos lá, eu vou dar um export default class product product created event, onde ele vai implementar um event interface aqui para a gente, onde ele tem dateTimeOccurred, aqui eventData, onde ele vai receber o novo eventData aqui para a gente, legal?

**[03:18]** Então é basicamente isso que vai acontecer com esse camarada aqui. Eu implementei essa interface agora aqui, legal? Então galera, olha só que interessante, o nosso evento ele é representado basicamente por uma classe que tem a data e os dados desse evento, e eu acabei de colocar aqui, legal? Agora o que é que eu preciso fazer aqui? Eu vou criar, eu vou importar meu eventDispatcher, legal? Eu já tenho o meu evento, mas agora eu preciso do meu handler, opa, eu preciso do meu handler, porque esse handler aqui é o responsável por executar alguma coisa.

**[04:06]** Então o que é que eu vou fazer? Eu vou criar aqui dentro do product uma pasta chamada de handler, e dentro dessa pasta vai ficar o nome de todos os handlers, então eu tenho um, por exemplo, uma pasta chamada onde eu tenho o productCreatedEvent, e o handler eu vou ter o que eu faço quando um product é created, tá? Então eu vou colocar o seguinte, olha só, vou criar um novo arquivo chamado de sendEmail when product is created.handler.test, legal?

**[04:54]** Então eu consigo saber o tempo inteiro o que que eu vou fazer quando um produto é criado, legal? Então esse cara aqui é o meu handler, então o que que eu vou fazer? Eu vou colocar export default sendEmail when product is created.handler, legal? Implement event handler interface aqui pra gente, vamos ver agora como é que vai funcionar esse camarada aqui, porque tá meio grande, deixa eu dar um enter aqui no implement. Então export default class, tá faltando, óbvio. Então olha só o que que a gente vai fazer aqui, galera.

**[05:44]** Eu tô importando esse cara aqui, então olha só que interessante, sendEmail when product is created.handler, e esse cara aqui, ele vai ter que ter um método chamado de handle. E olha só que interessante, show de bola, olha só que bacana galera, aqui eu tô colocando o que que eu faço quando esse handler for executado, ou seja, quando esse método handle for executado e receber esse nosso event, eu vou colocar sendEmail aqui pra gente, pra esse cara, legal? Então obviamente né, pra que eu não tenha que fazer uma implementação aqui de e-mail, o que que eu posso fazer?

**[06:32]** Eu tô dando um console.log aqui pra gente, tá? Mas olha só que interessante, vamos recapitular galera, se você já pegou de primeira, ok, mas eu tô querendo fazer isso, nem que eu seja um pouco repetitivo, só pra ficar claro pra todo mundo. Então esse sendEmail when product is created.handler é o que acontece quando o evento é chamado. Esse product created event é o evento que tem os dados do que acontece quando um produto é criado. E o event dispatcher, ele vai ter um método de registrar quando o nosso evento acabar trabalhando. Então aqui, o que que vai acontecer? Eu vou importar esse cara, a gente vai ter que criar um método aqui chamado getEventHandler provavelmente, pra fazer esses caras passarem.

**[07:29]** Então o que que eu vou fazer galera? Nosso próximo vídeo, somente pra esse vídeo não ficar muito lento, a gente vai fazer a implementação desse register pra ficar tudo bonitinho do jeito que a gente tá querendo. Beleza? Então um grande abraço aí, tudo de bom e até o nosso próximo vídeo.

---

← [Definindo teste para registrar evento](../m09-domain-events/f319-m09-a03-definindo-teste-para-registrar-evento.md) · [Registrando nosso primeiro evento](../m09-domain-events/f319-m09-a05-registrando-nosso-primeiro-evento.md) →
