---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "OCP"
aula: 1
titulo: "Entendendo o OCP"
duracao: "05:56"
status: transcrita
conteudo_id: 15426
video_id: "0f98d6a7-cfa4-4a05-9ca3-33f215b4a860"
temas: []
---

# Entendendo o OCP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [OCP](f413-m04-ocp.md)

← [Finalizando checkout e considerações](../m03-srp/f413-m03-a14-finalizando-checkout-e-consideracoes.md) · [Trabalhando com Strategy pattern](../m04-ocp/f413-m04-a02-trabalhando-com-strategy-pattern.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora a gente vai entrar numa outra letrinha aí do Solid, que é o OCP, o Open Close Principle, ou o princípio do aberto e fechado. Basicamente, o que esse princípio diz é que um componente, uma classe, ele sempre tem que estar aberta para extensão, mas fechado para modificação. E o que isso quer dizer no final das contas? Que tudo que nós criarmos, a gente, para ter uma modificação ali dentro, pode soar mal se você tem que ficar mudando algo o tempo inteiro. Se você tem uma classe que você tem que ficar mudando ela o tempo inteiro por conta de razões de outras classes, você vai começar a perceber que, um, você está quebrando o princípio da responsabilidade única, que a gente acabou de ver, mas também você está quebrando o segundo princípio, que é o open-closed.

**[00:58]** Então, basicamente, o que ele está dizendo é o seguinte, toda vez que você tem algo, você tem que criar ele de uma forma que ele seja extensível, ou seja, que você não tenha que ficar dando uma manutenção especificamente num componente, mas sim em componentes que podem formar esse componente principal. E aqui tem um exemplo muito claro aqui para a gente. Quando nós temos uma classe que começa a fazer um monte de if, ali a gente já tem um cheiro muito grande de que a gente está violando esse princípio. Então, olha aqui um exemplo claro aqui pra gente. Eu tenho aqui um report processo, um processador de relatório, né? Eu falo que eu quero processar, eu falo o tipo do relatório, e eu faço o if, se for PDF, eu falo que eu quero processar, eu falo o tipo do relatório, e eu faço o if, se for pdf, eu imprimo um pdf, se não, é um csv, se não, eu falo que eu não sei qual é o tipo desse relatório.

**[01:54]** E depois, para utilizar, eu crio um novo objeto, passo que eu quero um pdf, eu passo que eu quero um csv. Isso aqui é uma das coisas mais comuns do mundo de acontecer. Principalmente quando nós temos inicialmente uma única opção. A grande sacada quando a gente começa a violar esses princípios é quando no início da nossa aplicação a gente tem apenas uma opção. Então vamos imaginar que quem começou a desenvolver isso aqui, a gente só tinha a opção de PDF. Então era Process e sempre saía um PDF. Depois a gente teve a opção de CSV. O que aconteceu? Botou um tipo ali e fez um if. Mas perceba que todas as vezes que eu precisar adicionar um novo tipo aí dentro, o que vai acontecer?

**[02:46]** Eu vou ter que começar a aumentar o encadeamento desses ifs. E obviamente, aqui dentro a gente começa a colocar regras específicas de cada coisa. Mas independente das regras, o ponto é que cada vez que eu adicionar um novo tipo, eu vou ter que mudar essa classe. Então, essa classe deveria estar fechada para modificação. Eu não deveria precisar mudar essa classe enquanto eu adicionasse novos tipos ali para mim. E, para isso, nós temos aqui diversos exemplos que eu vou trazer, para que a gente consiga perceber como que isso aqui poderia ficar. Então vamos lá, eu tenho alguns exemplos aqui, resolvendo exatamente esse problema. Primeira coisa que a gente vai começar a trabalhar bastante daqui para frente são interfaces.

**[03:36]** As interfaces, no final das contas, elas geram um contrato claro para a gente, para que nós temos a possibilidade de ter a extensibilidade dos nossos componentes. Então, nesse meu caso, eu tenho um PDF report implementando essa minha interface, eu tenho um processamento e falo que eu fiz a minha impressão do meu PDF aqui. Do CSV, mesma coisa. Então, eu tenho o CSV report implementando o report, e aqui eu retorno a meu relatório em CSV. E aqui, final da história, eu tenho o meu report processor, onde aqui dentro eu recebo o meu tipo de relatório e mando fazer o processamento. Então, se você perceber, da forma como nós estamos trabalhando aqui, essa classe ela está fechada para modificação.

**[04:25]** Ou seja, eu não preciso mudá-la para que o comportamento de processar diferentes tipos de relatório seja alterado. E um ponto importante é quando eu digo que uma classe ela é fechada para modificação, não significa que eu nunca mais vou poder mudar essa classe. É lógico que eu posso mudar, mas eu tenho que mudar essa classe com uma outra intenção. Se a minha intenção for adicionar novos tipos de relatório, com certeza eu não deveria estar fazendo isso, porque ela está fechada para modificação. Agora, se eu quiser adicionar outras propriedades, que eu vou mudar o comportamento para uma outra necessidade, que não seja processar tipos de relatórios diferentes, aí eu vou fazer alteração.

**[05:14]** Então, a gente não pode levar isso a ferro e fogo. Mas o ponto importante é você conseguir entender que eu tenho aqui uma super flexibilidade. Então, o meu exemplo de uso é, eu crio um relatório, falo que eu vou querer esse relatório no formato de PDF, ou que eu vou querer no formato de CSV, e em tempo de execução, ele vai conseguir fazer essa mudança para mim. Beleza? Então, essa é a ideia mais básica, e eu acredito que é um exemplo bem escrachado mesmo aqui, em relação ao princípio do aberto e fechado. Mas sempre a gente vai perceber que nós temos algumas nuances e a gente vai começar a andar com essas nuances daqui pra frente. Então vamos nessa.

---

← [Finalizando checkout e considerações](../m03-srp/f413-m03-a14-finalizando-checkout-e-consideracoes.md) · [Trabalhando com Strategy pattern](../m04-ocp/f413-m04-a02-trabalhando-com-strategy-pattern.md) →
