---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Orquestração de eventos na camada de aplicação"
aula: 3
titulo: "Impedindo duplicação de publicação de eventos"
duracao: "05:44"
status: transcrita
conteudo_id: 12155
video_id: "2939c84b-c16c-48f7-a8cd-0ca0ea4b4c84"
temas: []
---

# Impedindo duplicação de publicação de eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Orquestração de eventos na camada de aplicação](f344-m23-orquestracao-de-eventos-na-camada-de.md)

← [Criando mediator para administrar os eventos de domínio](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a02-criando-mediator-para-administrar-os-eventos-de.md) · [Criando serviço para gerenciar regras de negócio de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a04-criando-servico-para-gerenciar-regras-de-negocio.md) →

## Transcrição

**[00:00]** Salve Dez, beleza? Continuamos essa saga aqui do nosso CodeSweep, nosso admin do catálogo. Na última aula nós criamos o Mediator e vai ser aquele cara que vai coordenar tanto os ouvintes dos eventos e também a publicação desses eventos para que os ouvintes sejam notificados. A gente testou isso na última aula. Acredito que tenha ficado bem claro o que vai acontecer, mas ainda assim a gente vai ter que integrar ele com o Nest, vai acontecer algumas coisas ali na frente. Mas tem algo que a gente precisa se preocupar e é algo muito comum de acontecer. A gente precisa evitar que, às vezes, o método publish pode ser executado com o mesmo agregado ou ficar disparando eventos duplicados e acontecer consequências ruins. Tornar a nossa regra de negócio inconsistente, ter resultados que não são os que a gente espera. Então, nessa aula, nós vamos adicionar um controle para saber os eventos que já foram disparados e os eventos que ainda não foram disparados. Então, toda vez que a gente chama ali o Mediator, ele só vai disparar os novos eventos. Então, bora lá.

**[01:12]** Chegando aqui no aggregate root, eu vou acrescentar aqui mais um set que vai ser o DispatchedEvents que esse carinha aqui vai armazenar os eventos que foram disparados. Então, a gente vai colocar aqui um novo método que eu vou colocar, que se chama MarkEventAsDispatched. Eu passo, então, o DomainEvent e acrescento ele ali. Então, marquei ele. Aí, eu vou criar o outro método que eu vou colocar, como é que eu vou chamar esse método? Eu vou chamar ele de OneCommittedEvents. Poderia ser um Undispatched também, porque o one acaba dando uma boa impressão. Então, eu quero pegar aqui todos os meus eventos do set. O compile até transformou já para um array.

**[02:42]** Então, eu quero filtrá-los. Para cada evento que eu tiver, eu quero ver se esse evento não está presente nos eventos que já foram despachados. Então, eu pego aqui os eventos que não foram despachados de fato. Então, vai ter uma pequena mudança aqui, porque nós vamos, em vez de pegar os eventos diretamente, inclusive, isso aqui poderia até ser privado, né? Não está colocando como tudo público. Eu quero pegar somente os eventos que não foram despachados. E aí, toda vez que a gente emitir aqui o evento, na verdade, eu já posso fazer antes aqui. Eu chamo o AggregateRoute, vou marcar o evento como despachado.

**[03:37]** Eu já quero aproveitar também e acrescentar um método aqui embaixo, porque, claro, a gente pode chegar num nível de complexidade da nossa aplicação, que o agregado ali eu quero limpar todos os eventos que ele tem. Às vezes eu posso querer mexer com ele novamente. É perigoso, né? Tem eventos lá que estão sendo armazenados. Então, eu posso ter um ClearEvents. Vou simplesmente fazer um Clear no Events e no DespatchEvents. Então, isso aqui é mais uma melhoria importante aqui. Deixa eu só ver se eu não esqueci nada. É isso aí. E a gente até poderia acrescentar um teste aqui pra essa parte. Esse aqui é muito simples, né?

**[04:32]** Fazer um testezinho aqui não faria mal. O Clear aqui também não faria mal, mas agora a gente só vai pegar os eventos que não foram despachados. Até eu tô com um teste rodando aqui, ó. O que interessa mais é o teste que a gente fez na aula anterior. Cadê? É esse aqui mesmo. Porque quando eu vi a IdleMainEvent, eu falei isso aqui não é um teste. É um teste que a gente colocou o stub. Então, ele acabou passando aqui, ó. Aí, a questão que seria legal aqui pra poder fazer o teste, poderia tentar publicar o evento de novo. E aí, o meu teste tem que passar, porque ele não vai disparar o ouvinte novamente. Porque quando ele for tentar publicar, tá marcado esse evento como já publicado. Então, ele não publica de novo. Então, show de bola.

**[05:37]** Já criamos essa parte aqui. Vamos avançando pra gente poder terminar essa implementação. É isso aí. E até a próxima.

---

← [Criando mediator para administrar os eventos de domínio](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a02-criando-mediator-para-administrar-os-eventos-de.md) · [Criando serviço para gerenciar regras de negócio de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a04-criando-servico-para-gerenciar-regras-de-negocio.md) →
