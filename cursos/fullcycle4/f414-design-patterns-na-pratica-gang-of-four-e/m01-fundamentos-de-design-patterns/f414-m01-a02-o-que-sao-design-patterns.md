---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Fundamentos de design patterns"
aula: 2
titulo: "O que são design patterns"
duracao: "07:12"
status: transcrita
conteudo_id: 15502
video_id: "108e2a71-f601-4c77-825e-d46410c20c3b"
temas: []
---

# O que são design patterns

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Fundamentos de design patterns](f414-m01-fundamentos-de-design-patterns.md)

← [Introdução e alinhamento de expectativas](../m01-fundamentos-de-design-patterns/f414-m01-a01-introducao-e-alinhamento-de-expectativas.md) · [Gang of Four](../m01-fundamentos-de-design-patterns/f414-m01-a03-gang-of-four.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos aí começar a nossa jornada para a gente falar sobre design patterns, né? E normalmente quando a gente escuta falar em design patterns, a tradução mais clara que normalmente o mercado usa, as pessoas usam, são basicamente padrões de projeto, tá? E normalmente quando a gente está falando padrões de projetos, são qualquer tipo de padrões que a gente consegue reconhecer em qualquer tipo de projeto e normalmente Pode ser padrão na hora que a gente está criando o código, pode ser padrão quando a gente está integrando sistemas, integrando componentes, padrões que vão nos ajudar a fazer deploy.

**[00:58]** Então, design patterns, de forma geral, são padrões que a gente usa para desenvolver software. Faz parte da disciplina de engenharia de software em si, beleza? Mas, o que acontece? Especificamente, nesse nosso curso, nós não vamos falar sobre os padrões mais, vamos dizer assim, gerais no mundo do desenvolvimento de software. Como assim esses padrões mais gerais? mundo do desenvolvimento de software. Como assim esses padrões mais gerais? São esses padrões que eu disse, padrões de integração, padrões para pipeline, padrões que nos ajudam a fazer comunicação entre sistemas. Nós vamos falar muito mais sobre padrões que a gente utiliza para desenvolvimento de código, principalmente. Para que a gente consiga criar classes, por exemplo, que a gente consiga controlar o comportamento e a interação entre os componentes e classes do nosso software, padrões para a gente conseguir estruturar tudo isso.

**[01:53]** Então, esse aí é o nosso objetivo. E para que a gente consiga fazer isso, nós precisamos entender pontos que são muito importantes e que, às vezes, a gente acaba nem pensando muito bem na hora que a gente vai utilizar. Então, quando nós estamos falando sobre design patterns, vamos dizer que eles são estratégias revolucionárias de desenvolvimento que transformam desafios complexos em soluções elegantes, permitindo que desenvolvedores criem sistemas mais robustos, escaláveis e intuitivos. E quando eu falo que são estratégias revolucionárias, eu acredito que você vai entender muito bem o que eu estou querendo dizer, conforme nós fomos passando toda essa parte mais de fundamento sobre os patterns, porque eles realmente conseguiram revolucionar, ou seja, eles conseguiram mudar completamente a forma como a gente escreve código.

**[02:56]** E o grande ponto é que existem muitas complexidades que a gente vai vendo ao longo do tempo, que esses padrões vão fazer com que esses problemas sejam mais simplificados e também vão fazer com que o nosso código fique muito mais fácil de entender, para que ele consiga criar sistemas que vão poder escalar, que toda vez que você desenvolve um software, você bate aquele óleo naquele padrão e aquilo ali, vamos dizer assim, ele está gritando para você de cara qual é a intenção daquele código ou daquele componente. Então, basicamente, quando a gente fala em design patterns, a gente está falando em resolução de problemas em comum.

**[03:49]** Você vai perceber que não existe nenhuma necessidade de você utilizar design patterns para problemas que não são conhecidos por você ou por quem for desenvolver o software. O design pattern, ele parte sempre de uma dor. Então, existem dores que são muito comuns nos processos de desenvolvimento do software. O design pattern, ele parte sempre de uma dor. Então, existem dores que são muito comuns nos processos de desenvolvimento do software. Então, no final das contas, quando você vê aquele tipo de dor específica, você sabe qual pattern você vai usar. E um ponto importante em relação a tudo isso, é que quando você está trabalhando com patterns, naturalmente, você consegue trabalhar de forma desacoplada, de forma com que você consiga mexer no comportamento da aplicação para que ele consiga trabalhar com diversos componentes.

**[04:34]** Então, isso nos ajuda no dia a dia a reutilizar e evitar com que o nosso código fique todo bagunçado, com responsabilidades em locais diferentes e tudo mais. E um outro ponto, que é um dos pontos que eu acredito que sejam também mais importantes, é a facilidade, uma vez que você conhece esses padrões, de identificá-los no código de outros desenvolvedores. Existe uma lei que foi criada, se eu não me engano, em 1974, nesse mundo de desenvolvimento de software, que ele diz que um dos pontos principais é a lei da familiaridade. O que isso significa? Significa que o quão mais similar, o quão mais familiar o código é para um grupo de desenvolvedores, esse software ele tende a conseguir evoluir de uma forma mais saudável ao longo do tempo. Por quê?

**[05:32]** Porque uma vez que você entende determinados padrões, você vai de cara entender o que aquilo faz, o padrão que aquilo está sendo utilizado, o porquê que aquele pedaço daquele software está sendo implementado daquela forma. E o mais bacana de tudo isso é que uma vez que você entenda de design patterns, não vai importar se você é júnior, se você é pleno, se você é sênior, se você é staff engineer. Isso aí é universal. É como se fosse uma língua. Não interessa se você é uma criança que, às vezes, fala um pouco errado um idioma, mas ainda assim um adulto vai conseguir entender. A criança, na maioria das vezes, também vai conseguir entender o que está sendo falado. Então, os patterns, eles acabam virando fundamentos para o desenvolvimento de um bom software nos diasos pro desenvolvimento de um bom software nos dias de hoje.

**[06:28]** Já faz um bom tempo sobre isso, muitas pessoas acabam tendo medo ou achando burocrático ou achando desnecessário. Já há pessoas que querem utilizar design patterns pra tudo e aí a gente acaba passando do ponto. Então, a nossa ideia é que os design patterns vão nos ajudar a pegar soluções que muitas vezes são complexas e deixar isso mais simples, simplesmente porque um dia algumas pessoas já passaram pelo problema que você está passando e para evitar que você erre da mesma forma, já existem vamos dizer assim, soluções pré-estabelecidas e conhecidas no mundo do desenvolvimento. Então, vamos seguir a partir daí.

---

← [Introdução e alinhamento de expectativas](../m01-fundamentos-de-design-patterns/f414-m01-a01-introducao-e-alinhamento-de-expectativas.md) · [Gang of Four](../m01-fundamentos-de-design-patterns/f414-m01-a03-gang-of-four.md) →
