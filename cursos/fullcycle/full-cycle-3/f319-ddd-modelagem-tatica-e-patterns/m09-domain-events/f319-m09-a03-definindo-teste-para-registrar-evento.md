---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Events"
aula: 3
titulo: "Definindo teste para registrar evento"
duracao: "04:49"
status: transcrita
conteudo_id: 7806
video_id: "7e35d910-e9c7-4f52-8b74-0bac74805e22"
temas: []
---

# Definindo teste para registrar evento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Events](f319-m09-domain-events.md)

← [Definindo interfaces](../m09-domain-events/f319-m09-a02-definindo-interfaces.md) · [Criando evento e event handler](../m09-domain-events/f319-m09-a04-criando-evento-e-event-handler.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente já tem as nossas três interfaces claras aqui, o que que eu vou fazer aqui pra gente, tá galera? Eu vou fazer o seguinte, nós vamos criar um teste pra gente verificar se as nossas implementações elas vão funcionar de verdade, tá? Então eu vou criar o seguinte, eu vou criar um arquivo chamado de event-dispatcher.spec.ts. Nesse cara aqui, o que que a gente vai fazer, eu vou dar um describe e eu vou colocar aqui domain-event-tests, legal?

**[00:48]** Vírgula esse cara aqui, show de bola, esse cara aqui, beleza? E agora aqui nesse camarada, a gente vai começar a trabalhar o seguinte, método por método do que a gente precisa, por exemplo, registrar um novo evento. Afinal de contas, a gente quer implementar esses camaradas aqui, certo? Então vamos lá, eu vou criar um método aqui, tá, chamado it should register an event-handler, legal?

**[01:38]** E aqui eu vou colocar essa nossa implementação. O que que eu vou colocar aqui, galera? Primeiramente eu preciso configurar o meu event-dispatcher, certo? Então eu vou criar aqui um const event-dispatcher é igual a new event-dispatcher, opa, deixa eu apagar tudo isso aqui porque não quero gerar nenhuma confusão agora que a gente nem tem o nome do nosso arquivo ainda. Aí o que que eu vou ter que definir? Eu vou ter que criar o nosso event-handler aqui também, tá?

**[02:24]** Só pra garantir que a gente tem um event-handler, eu vou fazer o seguinte, eu vou criar um novo evento pra gente brincar. Eu vou criar um evento chamado, por exemplo, sendEmailWhenProductIsCreatedHandler, eu vou chamar esse cara aqui. Eu vou colocar com esse nome handler pra gente saber que ele é um event-handler mesmo, tá? E agora o que que eu quero fazer? Eu quero dar um event-dispatcher, register, e aqui o nome do evento que eu quero dar aqui, vai ser ProductCreatedEvent, por exemplo, legal?

**[03:12]** Então o que que vai acontecer agora aqui pra mim, galera? Eu vou fazer o seguinte, agora que eu já registrei esse cara, eu vou dar um expect, eu vou dar um expect o seguinte, event-dispatcher.getEventHandlers, e aqui eu vou verificar se esse cara tem registrado esse evento aqui. Então eu vou colocar aqui, toBeDefined, legal? Ou seja, eu vou verificar se esse getEventHandlers tem o ProductCreatedEvent, ou seja, daí eu consigo garantir que esse cara existe, legal?

**[04:04]** E eu também, eu vou verificar o tamanho, quantos registros esse cara tem, tá? Então eu vou colocar aqui, esse cara, .length, legal, toBe1, porque daí eu sei que eu tenho um evento aqui no que eu tô trabalhando, legal? Obviamente que já é um começo aqui pra gente, legal? E agora eu acho que a gente, no nosso próximo vídeo, a gente pode iniciar a implementação desse método register do nosso event-dispatcher, beleza? Então até o nosso próximo vídeo.

---

← [Definindo interfaces](../m09-domain-events/f319-m09-a02-definindo-interfaces.md) · [Criando evento e event handler](../m09-domain-events/f319-m09-a04-criando-evento-e-event-handler.md) →
