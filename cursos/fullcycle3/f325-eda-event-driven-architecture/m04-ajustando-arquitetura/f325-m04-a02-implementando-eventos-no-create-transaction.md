---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 2
titulo: "Implementando eventos no create transaction"
duracao: "04:42"
status: transcrita
conteudo_id: 10542
video_id: "c52ea2f9-7be9-4aa0-a3e6-922a29146d77"
temas: []
---

# Implementando eventos no create transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [O que vamos fazer](../m04-ajustando-arquitetura/f325-m04-a01-o-que-vamos-fazer.md) · [Ajustando teste de create transaction](../m04-ajustando-arquitetura/f325-m04-a03-ajustando-teste-de-create-transaction.md) →

## Transcrição

**[00:00]** Bom, meu povo, o seguinte, então o nosso primeiro ponto aqui, o nosso primeiro passo aqui, no final das contas, é nós podemos importar aquele nosso pacote que a gente criou no nosso exemplo anterior, legal? Esse é o nome do nosso pacote, eu vou chamar ele de eventos. Se você está trabalhando com a linguagem Go, normalmente o pacote que são reutilizáveis, a gente cria ele numa pasta PKG, legal? E dentro da pasta PKG, a gente cola esse cara aqui. Então, é basicamente esse cara aqui que a gente desenvolveu, legal? Onde ele faz todo o nosso processo de registro de eventos aqui pra gente. Uma vez que eu tenho esse cara aqui com a gente, a gente consegue começar a colocar a mão na massa, tá? Então, qual que vai ser o nosso primeiro ponto aqui?

**[00:53]** Quando a gente está trabalhando com os nossos eventos, a gente tem algumas interfaces, que é o event interface, o event handler e o event dispatcher interface, legal? Como nós vamos, por exemplo, disparar um evento no nosso use case aqui, a gente vai ter que passar esse cara aqui no nosso, vamos dizer assim, no nosso construtor, tá? Por quê? Porque a gente vai trabalhar com inversão de dependência, inversão de controle, né? Assim a gente não fica dependendo necessariamente de uma implementação concreta. Então aqui, o que nós vamos fazer, galera? A gente vai fazer o seguinte, tá? Aqui no nosso processo, nós vamos colocar o seguinte, a gente tem o transaction gateway, o account gateway e agora eu vou colocar um event dispatcher aqui pra gente, tá? Que vai ser buscar de event.eventdispatcherinterface e além disso eu vou precisar disparar um evento, então vou utilizar esse evento também do meu event interface. Então vou colocar aqui, ó, transaction created, legal? E eu vou puxar esse cara de event.eventinterface aqui pra gente, legal? E agora, aqui, o que eu simplesmente vou fazer? Eu vou continuar esse cara aqui, eu vou passar quem que é o event dispatcher aqui, eu vou

**[02:33]** passar o nosso event dispatcher e aqui embaixo eu vou passar o nosso transaction created aqui também, ó, event dispatcher e transaction created aqui. E aqui em cima, obviamente, a gente vai colocar esse cara, né? Event dispatcher e transaction created. Então agora eu tô feliz e contente, por quê? Porque no final do dia, se eu quiser depois dessa transação emitir um evento, vai ficar muito fácil. Basta eu pegar esse evento, o transaction created, né? E dispará-lo através do nosso event dispatcher, legal? Então o que que eu vou fazer agora aqui? Aqui no final, antes de eu retornar o meu output, eu vou pegar esse meu cara aqui, ó, o C, né? Ponto, a transaction created e eu vou falar que o set payload desse cara vai ser o meu output. O que que isso significa? Eu tô pegando o meu resultado final e vou jogar isso para um evento, legal?

**[03:38]** Agora que o meu evento está recheado, né? Com o nosso set payload, o que que eu vou fazer? Eu vou dispará-lo. Então eu vou dar um event dispatcher, dispatch e vou passar esse meu evento pra cá. Acabou, galera! Com um ajuste super simples agora que a gente acabou de fazer, eu consigo despachar isso aí. Esses eventos, se eu tivesse vários que eu pudesse passar, eles iam acontecer de forma simultânea, de forma paralela, concorrente, por conta do goal que a gente trabalhou com as nossas goal routines. E aqui, beleza, a gente conseguiu mandar ver. Agora, o nosso grande ponto aqui que nós temos que pensar é o seguinte, tá? Uma vez que a gente realizou esse tipo de coisa, se a gente dá um goal test aqui, a gente já vai começar a falhar os nossos testes, então a gente tem que voltar a fazer os nossos testes passarem, legal? Então, vamos nessa!

---

← [O que vamos fazer](../m04-ajustando-arquitetura/f325-m04-a01-o-que-vamos-fazer.md) · [Ajustando teste de create transaction](../m04-ajustando-arquitetura/f325-m04-a03-ajustando-teste-de-create-transaction.md) →
