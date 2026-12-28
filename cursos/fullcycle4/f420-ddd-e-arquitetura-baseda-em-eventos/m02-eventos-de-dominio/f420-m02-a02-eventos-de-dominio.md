---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Eventos de domínio"
aula: 2
titulo: "Eventos de Domínio"
duracao: "04:21"
status: transcrita
conteudo_id: 17836
video_id: "6160a923-041c-4f6c-9b49-57b105bb016e"
temas: []
---

# Eventos de Domínio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Eventos de domínio](f420-m02-eventos-de-dominio.md)

← [Recapitulando DDD](../m02-eventos-de-dominio/f420-m02-a01-recapitulando-ddd.md) · [Definição](../m03-unit-of-work/f420-m03-a01-definicao.md) →

## Transcrição

**[00:00]** Bom, vamos aqui para a definição então de um evento de domínio. O Eric Evans diz que um evento de domínio é quando algo aconteceu que é relevante para os especialistas de domínio. Parece algo bem vago, parece que tudo que acontece no domínio é relevante para os especialistas de domínio, porém aqui em especial nós temos uma consequência em relação àquilo que aconteceu no nosso domínio. Nós podemos também pensar os eventos de domínio como sendo... uma mudança de estado de um agregado que gera um efeito colateral em outro agregado ou em outros agregados. Então, eu tenho uma alteração ali dentro do meu domínio e por consequência daquela alteração, eu preciso alterar outros agregados, eu tenho ali um efeito colateral. Bom, atente-se quando ouvir. Então, quando você estiver em uma reunião ali com um especialista de domínio, se você ouvir... Quando tal coisa acontecer, faça isso.

**[00:58]** Provavelmente você está aqui diante de uma situação em que você vai precisar utilizar um evento de domínio. Por exemplo, quando um pedido for criado, é preciso que seja gerada uma nota fiscal. Quando o pedido for criado, é preciso que seja dada baixa no estoque daquele produto, certo? Então, nós temos aí... uma alteração que acontece no agregado de produtos, na verdade a criação de um novo agregado, que também se encaixa aqui nessa mudança de estado, mas que gera um efeito colateral. Eu preciso gerar uma nota fiscal, eu preciso dar baixa no estoque, então eu vou impactar outros agregados em consequência daquilo que aconteceu ali com o meu pedido. Algo que você pode ver também é se isso ocorrer, faça tal coisa, ou então notifique-me se...

**[01:48]** A quantidade de itens daquele produto no estoque atingir determinado valor. Tudo isso daqui são, ou todas essas frases daqui são indícios de que você vai precisar de um evento de domínio, tá? Bom, eventos de domínio em um bounded context, não confunda aqui com banco de dados, tá? Bounded context pode ser importante em outro bounded context. Então, como eu disse anteriormente, nós podemos ter ali... um bounded context de pedidos, a criação de um pedido vai gerar um evento de domínio, mas aquele evento de domínio, ele pode ser importante para um outro bounded context, para o bounded context, por exemplo, de emissão de nota fiscal, se é que há esse bounded context, ou então para um bounded context de gerenciamento de estoque.

**[02:37]** São dois contextos diferentes, porém um... ele sofre alteração, ele sofre um efeito colateral em consequência de um Evento de domínio que surgiu aqui no primeiro. Beleza? Então, é importante nós entendermos isso, que os efeitos colaterais vão acontecer não somente dentro daquele contexto de balada, e nós vamos trabalhar provavelmente com comunicação assíncrona, com mensageria, ou então mesmo comunicação assíncrona. A questão aqui não é como esses contextos vão se comunicar, ou como esses agregados vão se comunicar, mas sim, que nós temos um interesse de um agregado em relação ao que aconteceu em outro agregado. Agora, decisões arquiteturais podem exigir a emissão desses eventos de forma mais prolífica do que o especialista do domínio requer. Ou seja, dependendo de algumas decisões que nós tomarmos de forma arquitetural, às vezes nós vamos precisar emitir mais eventos do que aquilo que de fato é necessário, do que aquilo...

**[03:41]** imposto ali pelo especialista do domínio, como é o caso da adoção de Event Sourcing. Quando nós trabalhamos, por exemplo, com Event Sourcing, sobre o qual nós vamos falar mais adiante, basicamente toda mudança de estado que acontece no nosso domínio vai gerar um evento. Então, não é somente aquilo que o especialista de domínio diz que deve ser um evento de domínio, não. Tudo que altera uma alteração, tudo que altera, melhor dizendo, o estado, do nosso domínio precisa gerar este evento por conta dessa decisão arquitetural, beleza?

---

← [Recapitulando DDD](../m02-eventos-de-dominio/f420-m02-a01-recapitulando-ddd.md) · [Definição](../m03-unit-of-work/f420-m03-a01-definicao.md) →
