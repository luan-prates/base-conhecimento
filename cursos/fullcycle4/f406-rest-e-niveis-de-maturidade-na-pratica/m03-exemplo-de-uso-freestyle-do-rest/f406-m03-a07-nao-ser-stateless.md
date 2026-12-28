---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 7
titulo: "Não ser stateless"
duracao: "07:33"
status: transcrita
conteudo_id: 14745
video_id: "494da885-31a1-4a9b-9a2c-b8ed3643dfb6"
temas: []
---

# Não ser stateless

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Uso pobre dos status code](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a06-uso-pobre-dos-status-code.md) · [Difícil de cachear](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a08-dificil-de-cachear.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a nossa saga aqui, o nosso exemplo, o nosso exemplo freestyle do nosso curso de REST. Agora vamos falar sobre a parte do cart está sendo implementada utilizando cookie, né? Então eu tenho que pegar na hora que eu fiz aqui a criação do carrinho, ele fica lá na seção do servidor, vem como cookie para o cliente, e o cliente sempre tem que passar no get cart, no remove itemCart, no removeItemFromCart, no clearCart, e no createOrder.

**[00:52]** Então, eu já tenho aqui, no momento, essas operações que estão utilizando cookie. Quando eu estou utilizando cookie, eu não estou trabalhando com o conceito de stateless, porque o estado, na verdade, o servidor vai precisar conhecer o estado para poder processar alguma coisa, a gente vai estar saindo daquele princípio do REST que a gente precisa fazer o envio da request e o servidor não precisa de consultar um estado para que ele faça o processamento daquela request. O cliente tem que enviar a request do zero e permitir que o servidor processe ela de forma independente.

**[01:40]** Por quê? O que vai acontecer aqui? Se eu tiver lá pegar o readme. Se a gente acabar tendo essa sessão que é criada ali do lado do servidor... Em memória... Aí complicou. É porque se eu tiver réplicas dessa aplicação, réplica 1, réplica 2 e réplica 3, quando criou o carrinho, criou aqui na réplica 1. Criou o carrinho. Aí na hora que eu vou fazer a compra, na verdade não tem como garantir, né? Na hora que eu vou fazer a compra, na verdade não tem como garantir, né? Você, se você enviar para a réplica 2, o que está aqui na memória da réplica 1 não está na réplica 2.

**[02:37]** Então na hora que você vai criar o pedido, criar a ordem, você não tem acesso. Ele vai falar que não existe, porque ele não tem acesso. E aí, como que a gente vai gerenciar isso? Aí existem estratégias que podem ser feitas Stick session, na verdade Quando você tem o balanceador de carga na frente dessas aplicações Aí você vai ligar o usuário a essa réplica indefinidamente Independente do número de requests que elas estão recebendo aqui. Se eu criei o carrinho nessa réplica, as outras chamadas vão acabar indo somente para a réplica 1. Eu tenho problema de escala aqui, porque se eu ligo o usuário a essa réplica, ela está totalmente dependente dela.

**[03:27]** Lembra lá do princípio que eu tenho que conseguir trocar, escalar, sem que isso afete, sem que o cliente fique acoplado ao servidor? E aqui a gente está fazendo esse acoplamento. Eu tenho que conseguir criar aqui quantas réplicas forem, inclusive essa réplica aqui, ela pode morrer a qualquer momento, e eu continuar trabalhando com a minha aplicação. Aí eu posso pensar assim, tá, então eu não vou trabalhar com a seção do servidor em memória, a gente pode trabalhar a princípio em arquivo, e aí ter aqui um compartilhamento de um sistema de arquivos entre essas réplicas mas mesmo assim, quando eu recebo a chamada a gente vai ter que recuperar essa sessão, pra poder avaliar lá tudo bonitinho e aí permitir que essa solicitação seja feita, vamos supor que criar o pedido, eu poderia enviar para qualquer réplica, não tem problema, porque está todo mundo ligado ali ao files, mas aí o que a gente vai acabar tendo, se você não se preocupar, como eu estou trabalhando com arquivo, eu posso ter uma disputa para poder escrever nesse file aqui e gerar um problema de concorrência entre eles.

**[04:47]** Aí eu tenho um problema de performance. Se eu jogasse para um banco de dados ou um lugar externo que fosse mais adequado, inclusive eu conseguiria fazer com que o usuário acessasse um outro browser do celular e continuasse ali com o carrinho, beleza. Mas mesmo assim é aquela história. lá e continuasse ali com o carrinho, beleza. Mas mesmo assim é aquela história, né? Para que o servidor processe aquela requisição, ele precisa recuperar um estado do usuário que o HTTP não está fazendo para que ele faça o processamento. E aí mesmo assim eu vou ter problemas ali para poder fazer o escalonamento, né? Porque na hora, dependendo do banco de dados que eu esteja fazendo, eu tenho que tomar cuidado com a minha tabela de sessão a minha tabela de sessão muitas vezes pode ter muita escrita e leitura nela e isso está impactando na performance do meu servidor aí a gente vai ter que lidar com os problemas dessa sessão, sendo que a gente poderia estar trabalhando de forma stateless. A questão aqui também não é a gente fazer a demonização de sessão e cookie, por quê?

**[05:48]** Essa forma que se fazia lá no começo da web para que a gente mantivesse o usuário autenticado, porque justamente a natureza do protocolo HTTP é stateless, sistemas hoje continuam utilizando sessão e cookie, mas a questão que a gente está falando aqui é de uma API que quer ter uma interface de comunicação permitindo trabalhar com aqueles princípios lá de ser escalável, status, independente, que eu possa criar várias réplicas, posso colocar servidor proxy na frente, posso fazer tudo isso. Então, sempre quando é status, eu tenho uma série de barreiras. Mesmo que eu jogue isso para um terceiro que é o banco de dados, mesmo assim tem que ficar recuperando e gerenciando essa sessão e aí tem outros problemas também que vão acontecer na sua aplicação. Então, a gente precisa resolver isso aqui. Nós não vamos trabalhar nessa questão do carrinho aqui com cookie, nós vamos ter que encontrar uma forma, o usuário não está autenticado mas a gente vai ter que encontrar uma forma de trabalhar e segura para que ele possa adicionar os produtos no carrinho mesmo que ele não esteja autenticado existem muitas APIs que na verdade vão trabalhar de forma híbrida, elas trabalham com JWT, trabalham também com o KUK.

**[07:07]** Isso é até aceitável, mas você tem que ter a consciência que você vai ter esses problemas para poder tornar isso independente porque você acopla o estado da sessão sempre lá, o cliente e também o servidor. Você pode ter isso, mas você sabe que você vai ter que lidar com esses problemas. A consciência é essa. Então, show de bola, pessoal. Então, vamos seguindo a nossa saga. É isso aí. E até a próxima.

---

← [Uso pobre dos status code](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a06-uso-pobre-dos-status-code.md) · [Difícil de cachear](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a08-dificil-de-cachear.md) →
