---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Fundamentos de design patterns"
aula: 4
titulo: "Background de cada um"
duracao: "09:50"
status: transcrita
conteudo_id: 15504
video_id: "5523a685-869f-4181-b99a-13310441e276"
temas: []
---

# Background de cada um

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Fundamentos de design patterns](f414-m01-fundamentos-de-design-patterns.md)

← [Gang of Four](../m01-fundamentos-de-design-patterns/f414-m01-a03-gang-of-four.md) · [Estratégico vs Tático](../m01-fundamentos-de-design-patterns/f414-m01-a05-estrategico-vs-tatico.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos falar aí um pouquinho de forma individual sobre essas quatro pessoas que nos ajudaram muito e nos ajudam muito até hoje no mundo do desenvolvimento de software a Gang of Four o primeiro nome, eu acredito que ele é o mais conhecido na comunidade até hoje ele é chamado de Eric Gama ele foi um dos principais autores do livro do Gang of Four do Design Patterns ele, né, se você é do mundo Java, provavelmente você já utilizou, já ouviu falar do JUnit então ele foi um dos criadores aí do JUnit se você também é do mundo Java eu acredito que em algum momento ou você já utilizou ou utiliza ainda a IDE, o Eclipse.

**[00:46]** Eu utilizei o Eclipse por muito tempo e utilizei o Eclipse como base até mesmo para utilizar outras linguagens de programação de tão flexível que o Eclipse é. Então, está aí também o dedo do Eric Gama. E aí, tem um ponto super importante também. Se você usa o VS Code, saiba que ele foi um dos líderes para a criação do VS Code que você usa aí no seu dia a dia. teve um foco muito grande em produtividade, foco no desenvolvedor, focando realmente em conceitos de computação e criação aí de ferramentas que a gente acaba utilizando até hoje, tá?

**[01:31]** Então, tá aí Eric Gama, eu acredito que vale a pena depois você dar uma olhada, vai até no YouTube, tem até apresentação dele falando do VS Code, é muito louco isso aí, tá? A gente tem o Richard Helm, ele também é coautor do livro de Design Patterns, trabalhou muito tempo na IBM, na Austrália mais especificamente, focados na área de consultoria e normalmente para grandes empresas e trabalhou muito forte inclusive em toda essa adoção do mundo de tecnologias orientadas a objetos. Também pesquisador na área de computação, trabalhou muito com a parte de banco de dados, e tem dois pontos importantes aí, que são prêmios que não sei se você já ouviu falar, mas são prêmios que não são dados pra qualquer tipo de pessoa, tá? Existe um prêmio que ele é chamado de Doll Nygard Prize, né?

**[02:29]** Esse prêmio, ele foi dado em homenagem a duas pessoas, que é o Ohan, que eu toda vez, é Doll, que toda vez eu tenho dificuldade pra falar o nome dele, e Christian Nygard, que foram pioneiros, na realidade, na área de orientação a objetos, que foram os criadores do Simula, né, que foi a primeira linguagem orientada a objetos que a gente viu, né, então é muito importante entender esse tipo de prêmio, tá? E somente pra você ter uma ideia, outras pessoas que acabaram recebendo esse prêmio, por exemplo, é a Bárbara Liskov, que ela é uma cientista da computação, e a gente sabe que quando a gente está falando do SOLID, existe o L do SOLID, que é o Liskov Substitution Principle, e esse Liskov é por conta exatamente da Barbara Liskov.

**[03:26]** Então, ela também é uma das pessoas que acabou recebendo esse prêmio aí, tá? Então, tem outros prêmios aí super famosos também, que é baseado aí na Association for Computing Machinery, né? E tanto ele quanto o Ralph Johnson também receberam esse prêmio por esses pontos de pesquisa, essa parte de orientação a objetos e tudo mais. Já o Ralph Johnson, ele focou muito nessa área de pesquisa e desenvolvimento. Ele foi um dos pioneiros na comunidade do Smalltalk. O Smalltalk, vamos dizer, como se fosse a segunda linguagem orientada a objetos que foi criada. Ela foi influenciada diretamente pelo Simula, que foi a linguagem que a gente acabou de falar que o Nygaard acabou criando.

**[04:14]** Uma coisa interessante é que ele começou a criar um dos primeiros frameworks orientado a objetos, nesse caso foi para Smalltalk, mas saiba que hoje a gente utiliza frameworks, a gente está falando lá na década de 70, o camarada estava criando framework também. Ele criou também, em relação para o Smalltalk, algo que é chamado de Refactoring Browser. Só para você ter uma ideia, eu acredito que você em algum, já utilizou na sua IDE, por exemplo, extrair métodos que estão dentro de uma classe ou extrair funções ou pedaços de código para modularizar, para refatorar. Todos esses tipos de conceito, de extrair funções, de extrair métodos e tudo isso, tiveram uma influência exatamente desse refactoring browser que ele foi criado lá para a Smalltalk também.

**[05:09]** Uma coisa interessante do Rolf Johnson, apesar dele não ter criado frameworks específicos para isso, ele também foi um dos pioneiros a começar a falar em programação concorrente e paralela. Então, isso aí é muito, mas muito interessante mesmo. Por exemplo, quando a gente tá falando hoje de concorrência, paralelismo, quando a gente tá falando, por exemplo, de race condition, todos esses tipos, né, deadlocks, toda essa parte de escalabilidade, também a gente teve influência também do Rolf Johnson, então hoje em dia pode parecer muito comum a gente falar em programação paralela, programação concorrente não sei qual é a sua idade nesse momento mas, por muitos anos, né, a gente trabalhou, eu trabalhei com máquinas que só tinha uma CPU, né um core, um núcleo de processamento.

**[06:06]** Então, até mesmo pra parte de paralelismo, isso quase que não existia, né? Hoje em dia, todas as máquinas, elas já nascem nesse mundo multicore. Então, quando a gente vê pessoas fazendo esses tipos de discussão, a gente consegue perceber, né? O quão, entre aspas, evoluído essa galera é, inclusive, para tratar de problemas altamente complexos que a gente sofre até hoje também. Ele recebeu os mesmos dois prêmios que o Richard Helm recebeu também. E por último, pessoal, e não menos importante, tem o John Vlissides. Esse camarada, infelizmente, faleceu em 2005 de câncer. Ele trabalhou muito na área de pesquisa e desenvolvimento na IBM.

**[06:55]** Ele também é autor de um livro chamado de Design Patterns, Pattern Hatching, Design Patterns Applied, que foi feito em 1998, onde aprofunda cada vez mais a utilização mais aplicada dos patterns que ele mesmo ajudou a criar. Uma coisa interessante também é que hoje em dia a gente está muito acostumado a criar interfaces gráficas. Essas coisas já vêm naturalmente, mas antigamente, quando a gente programava em C e depois em seguida em C++, criar as interfaces gráficas eram algo extremamente complexos, né? E ele foi um dos co-desenvolvedores de algo que é chamado de Interviews, que é uma espécie de um framework pra você conseguir fazer desenvolvimento de interfaces gráficas.

**[07:45]** E ele é coautor, isso foi desenvolvido lá em Stanford, foi liderado por um cara chamado Mark Linton, mas ele supervisionou todo esse tipo de processo. E esse framework, essas bibliotecas chamadas de interviews, ela acabou influenciando todos esses projetos que a gente tem hoje para a criação de bibliotecas gráficas. Obviamente que hoje em dia a gente faz quase tudo no browser, mas por muito tempo a gente dependia muito do Qt, do GTK, do Java Swing, por exemplo. Então, todas essas bibliotecas, elas também tiveram, foram influenciadas pelo desenvolvimento dessa biblioteca de interface gráfica chamada Interviews também, ele teve uma batalha contra o câncer, infelizmente ele veio a falecer mas também uma coisa interessante é que essa ACM SIGPLAN, que também é uma é uma, como se diz, é uma associação, essa associação normalmente ela cria prêmios com o nome de pessoas, isso aí é muito interessante, então essa SIGPLAN é chamada de Special Interest Group on Programming Languages.

**[09:06]** E, depois que ele morreu, o que aconteceu? Essa SIGPLAN criou um prêmio chamado John Vlissides. Então, quem recebe essa, vamos dizer, essa honraria, recebe o prêmio John Vlissides, exatamente pelas contribuições que o John Vlissides fez exatamente pelas contribuições que o John Vlissides ele fez ao longo desses anos, legal? Então eu acho que deu pra dar uma passada sobre esses quatro camaradas, eu acho que mereceu eles mereceram claramente um vídeo ou talvez um curso inteiro só das contribuições que eles fizeram mas é importante a gente né, ter um pouco mais de noção do background dessa galera, beleza? Então vamos seguir aí com o nosso curso

---

← [Gang of Four](../m01-fundamentos-de-design-patterns/f414-m01-a03-gang-of-four.md) · [Estratégico vs Tático](../m01-fundamentos-de-design-patterns/f414-m01-a05-estrategico-vs-tatico.md) →
