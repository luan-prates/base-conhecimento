---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 16
titulo: "Primeiro Teste"
duracao: "07:29"
status: transcrita
conteudo_id: 11314
video_id: "0c4c5d40-0839-4ff5-99ac-89f88e0461c1"
temas: []
---

# Primeiro Teste

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Setup De Testes](../m01-introducao/f331-m01-a15-setup-de-testes.md) · [Icones E Plugins](../m01-introducao/f331-m01-a17-icones-e-plugins.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Vamos dar continuidade aqui no nosso projeto, agora a gente vai, de fato, pôr um pouquinho a mão na massa a questão de testes, né? Entender mais ou menos aqui o que a gente pode estar fazendo depois da nossa configuração. A gente agora tem que criar o nosso primeiro teste, né? Então, vamos aqui e sem mais delongas, vamos direto ao nosso código. Então, olha só, temos aqui o nosso documento onde a gente estava editando o nosso package.json e agora a gente já tem uma configuração rodando. A primeira coisa que eu quero testar é o nosso hook aqui. O nosso hook aqui tem uma lógica, sim. Então, no nosso projeto nós sabemos que ao scrollar a nossa barra de navegação ela tem que aplicar um background e para isso a gente utiliza esse useScroll aqui.

**[00:50]** O que ele faz, ele tem um eventListener sendo atrelado a ele e ele muda uma variável de acordo com esse eventListener, beleza? Dito isso, vamos vir aqui, eu criei duas pastinhas, eu criei uma chamada hooks e uma componente. Nesse hooks eu já coloquei o useScrollPatch para que a gente comece a testar. Então, a primeira coisa que a gente vai fazer é importar o nosso componente, eu vou utilizar aqui o arroba appHooks useScroll porque a gente já adicionou isso aqui como nosso alias, então fica mais fácil de achar os nossos componentes e esse import fica bem tranquilo pra gente. A gente vai ter aqui o nosso describe, o nosso bloco de descrição onde nós vamos iniciar os nossos testes. Então, aqui eu vou ter um it, né? A única coisa que eu vou ver aqui é se ele deve responder a eventos de scroll.

**[01:40]** Então, a gente pode utilizar o nosso syntax, it should respond to scroll events. Maravilhoso, perfeito. Com isso, aqui agora a gente já pode iniciar o nosso teste. A primeira coisa que eu vou ter que fazer, quando a gente está lidando com hooks, a gente tem que renderizar esses hooks. E pra isso, nós já instalamos aqui o TestingLibraryReact que ele vai nos ajudar a renderizar. Então, olha só, a gente tem um exemplo aqui onde eu iria renderizar esse hook, useScroll, e aí com o resultado, eu poderia utilizar o resultado.current, que é o resultado corrente, e esperar que ele seja reload.

**[02:28]** Vamos rodar esse teste aqui, ele vai falhar. Eu vou fazer primeiro o import. A gente vai importar. Maravilhoso, se eu vier aqui, o nosso teste, claro que ele vai falhar, porque nós não estamos renderizando hello world, né? A gente recebeu false. Então, por enquanto, tudo certinho. Nosso hook está funcionando da maneira esperada. O valor inicial, de fato, é falso. Então, vamos agora mudar essa expressão aqui pra que a gente possa, de fato, ter um teste mais próximo da realidade, que a gente vai ter de fazer um evento de scroll.

**[03:16]** Como é que eu trabalho evento de scroll na nossa aplicação? Nós temos acesso ao global, né? Então, aqui eu tenho o global, o objeto global, e dentro dele nós temos o window. Então, se eu viesse dentro de uma página e rodasse esse comando, window.scroll y, sem, automaticamente essa página iria ser scrollada sem pixels. A gente pode testar, inclusive, isso pra entendermos como é que essa API do window.scroll está funcionando. Então, a gente pode fazer esse teste simplesmente aqui. Vamos abrir a documentação do MDN. E aí, aqui ele vai explicar que essa propriedade é uma propriedade de valor read-only, né? Então, a gente está aqui simplesmente a quesito de teste, né? Como se fosse uma variável aqui que a gente pode estar utilizando justamente pra isso.

**[04:03]** E se você der um window.scroll, de fato, a gente vai fazer o evento, a gente vai performar o evento de scroll. Então, olha só, se eu vier aqui, a gente conseguiu scrollar a nossa página, né? Porque eu modifiquei esse valor do window.scroll y. Eu adicionei, vou chamar ele aqui de 2. Vamos fazer a mesma coisa. E a gente tem aqui o nosso scroll. Então, se eu vier aqui acessar, olha só, nós temos aqui window.scroll y 2. Beleza, perfeito. Vai servir aqui pro nosso exemplo. Então, a gente vai ter que fazer isso aqui. E logo, em seguida, a gente teria que despachar um evento de scroll, né?

**[04:51]** Então, a gente pode também utilizar global window.expectEvent, newEvent, e aí a gente chama ele de scroll. Se eu fizer só isso aqui, eu já poderia vir aqui e esperar, né? Dar um expect e o nosso result aqui fosse 100. Mas se eu salvar, olha só o que vai acontecer. Primeira coisa é que o valor vai estar falso, né? Então, posso até mudar aqui pra true. Nada vai mudar. E ele vai me dar um warning bem grande, olha só. Eu não estou, de fato, utilizando o hook da forma que ele deveria ser utilizado. Por que a gente tem que garantir que esses eventos sejam despachados?

**[05:38]** Pra que a gente possa depois fazer a sessão do teste, a gente vai ter que utilizar dois carinhas aqui. A primeira coisa é que a gente vai ter que utilizar o act, né? Pra fazer o wrapper do nosso hook. Então, aqui eu vou importar ele. E aqui, a primeira coisa que a gente vai fazer é dar um act. Ou seja, eu vou ter certeza de fazer o despacho desse evento aqui. Pra depois, sim, vir aqui e garantir que esse evento vai estar sendo disparado dentro do meu JSDOM. Pra que eu possa, de fato, fazer a sessão em cima dele. E aí, daí, o que a gente pode fazer? Eu posso até vir aqui e a gente pode logar as modificações. E, logo em seguida, a gente pode adicionar o caso que está faltando, que é o que?

**[06:26]** É o caso da negativa, que a gente vai vir aqui. Vai scrollar pra uma posição zero. Então, eu vou ter certeza que meu valor agora deve ser falso. Então, eu vou vir aqui. E pronto. Agora sim, o nosso hook foi testado. E aí, o que a gente pode fazer é verificar que agora a gente tem o nosso primeiro teste passando. O que é fantástico, maravilhoso, beleza? Então, com isso, o nosso teste agora já está performando legal. Nós vimos aqui e adicionamos o nosso primeiro arquivo de teste. E agora, temos aqui o nosso primeiro teste já passando, beleza?

**[07:12]** Então é isso, pessoal. Eu espero que você tenha curtido essa aula. Se ficou alguma dúvida, manda uma mensagem, fala aí com a gente. A gente vai ficar muito feliz de receber o feedback de vocês. Se vocês estão querendo ver mais alguma coisa, eu vou ficando por aqui. E eu vejo você no próximo. Até mais.

---

← [Setup De Testes](../m01-introducao/f331-m01-a15-setup-de-testes.md) · [Icones E Plugins](../m01-introducao/f331-m01-a17-icones-e-plugins.md) →
