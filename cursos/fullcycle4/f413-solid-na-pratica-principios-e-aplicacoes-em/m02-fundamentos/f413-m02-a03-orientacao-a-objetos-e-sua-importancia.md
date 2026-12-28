---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "Fundamentos"
aula: 3
titulo: "Orientação a objetos e sua importância"
duracao: "10:22"
status: transcrita
conteudo_id: 15375
video_id: "3e3cc5cc-8a89-4cab-96ee-0bef65c4173e"
temas: []
---

# Orientação a objetos e sua importância

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [Fundamentos](f413-m02-fundamentos.md)

← [Um pouco de história](../m02-fundamentos/f413-m02-a02-um-pouco-de-historia.md) · [Necessidades de princípio de projetos de software](../m02-fundamentos/f413-m02-a04-necessidades-de-principio-de-projetos-de-software.md) →

## Transcrição

**[00:00]** Bom pessoal, conforme eu falei pra vocês no vídeo anterior Agora chegou a hora de a gente falar um pouco Sobre como que Essas coisas todas surgiram Até a gente chegar nesse ponto Do Solid, legal? Então vamos nessa galera, vamos falar sobre isso agora aqui Primeira coisa que a gente tem que entender É que a programação Orientada a objetos Ela é um dos Principais elementos Nesse caso, para que o Solid exista. E poucas pessoas, de forma geral, conseguem compreender ou sabem de onde veio essa história da orientação a objetos. Então, eu quero trazer para vocês rapidamente uma timeline para que vocês entendam como que as coisas surgiram, beleza?

**[00:46]** Então vamos lá. Então é o seguinte, nós tivemos aí alguns conceitos que foram trazendo a ideia de orientação a objeto ao longo dos anos, tá? Só pra você ter uma ideia, lá pra 1960 a gente começou, né, a gente não, né, eu não tava lá naquela época, mas a necessidade de criar cada vez softwares mais complexos foi aparecendo, né? Então, a gente começou a ter tipos diferentes de sistemas, tipos diferentes de computadores, de capacidade computacional e formas de você desenvolver as coisas, né? você desenvolver as coisas, né? Então, lá, né, em 1900, né, na década de 60, né, adivinha só em que ano que nasceu uma coisa chamada Simula 67, que é considerada hoje em dia a primeira linguagem de programação orientada a objetos, tá?

**[01:39]** Na realidade, as três coisas que ela trazia de forma muito clara pra gente era o conceito de classes, objetos e herança. Então, quando as coisas começaram a tomar corpo, da forma como a gente vê hoje em dia, que no final das contas são pilares básicos da orientação a objetos, elas começaram aí nessa época de 1960, beleza? O que que acontece? O grande ponto é que com essa chegada desse símula 67, nós começamos logo na década seguinte, lá na década de 70, a ter necessidades de computação diferente, né? E o que que acontece?

**[02:26]** Foi criada uma linguagem naquela época chamada de Smalltalk, ou seja, a ideia dessa linguagem especificamente foi trabalhar realmente com orientação a objetos, fazer com que os componentes pudessem se conversar. Eu acho que essa aqui é a grande sacada, inclusive, da orientação a objetos. Então, a Smalltalk, nesse ponto, ela acabou virando, vamos dizer ali, uma precursora com um peso muito maior, ainda mais por conta da empresa na época, a Xerox, e as coisas foram crescendo. Então, os agentes se comunicam, os objetos acabam trabalhando em conjunto. Eu consigo ter modelagem de informações. Então, essa que foi de forma bem inovadora, vamos dizer ali, o surgimento do Smalltalk, tá? Então, toda vez que você ouviu o Smalltalk, você se liga que foi ali um dos precursores pra gente ter a orientação a objetos que nós temos hoje.

**[03:25]** Conforme as coisas vão evoluindo, eu estou trazendo aqui para vocês alguma timeline para que vocês consigam entender. Em 1980, a orientação a objetos se consolidou realmente. Em 83, e esses dados que eu estou trazendo para vocês, eles são aproximados, mas eu dei uma boa pesquisada em relação a esses anos. A gente teve o desenvolvimento do Objective-C, que na realidade é o que a Apple usa até hoje na sua computação. Obviamente que houve toda uma migração, uma criação de uma nova linguagem, a Swift e tudo mais, mas o Objective-C é uma das linguagens que, naquele momento, começou a utilizar orientação a objetos.

**[04:10]** Em seguida, o C++, a grande sacada do C++, com a diferenciação do C, na realidade, foi a ideia também da orientação a objetos, e aí já começando a utilizar aqueles conceitos de encapsulamento, polimorfismo e etc. Agora, uma coisa interessante, e que poucas pessoas saibam, que em 86, teve um cara chamado Bertrand Meyer, esse cara também lançou uma linguagem de programação chamada AFEL, e essa linguagem acabou formalizando, vamos dizer, a programação por contrato. Ou seja, não adianta eu ter apenas os objetos. Esses objetos, eles precisam ter contratos claros para que eles consigam se comunicar.

**[05:01]** E nesse momento, a gente teve ali a grande obra, vamos dizer, a obra mais emblemática da época, em 1988, que foi o livro publicado por ele chamado de Object Oriented Software Construction. Basicamente, a grande sacada dele realmente ali foi a produção da utilização de contratos, tá? Então, se a gente tem alguém, inclusive, óbvio, muitos desenvolvedores e pessoas geniais acabaram criando as linguagens e tudo mais, mas essa obra foi muito emblemática porque ela acabou baseando inclusive muitos princípios que inclusive o Solid hoje utiliza, tá? Por isso que não dá pra falar de Solid sem falar sobre orientação a objetos, tá?

**[05:52]** E conforme isso foi se popularizando, aí as coisas acabaram entrando, vamos dizer, como que a gente chama de mainstream, né? No popular, no que as pessoas no dia a dia acabam desenvolvendo de uma forma muito mais amigável, aceitável. Ou seja, entrou naquele hype onde as pessoas realmente viram que dava para investir aprendendo nisso. Então, entre aí 89 a 91, na realidade, o Python começou a ser desenvolvido em 89 e a versão, eu acho que a versão 1 dele foi em 91, né? O Python foi lançado com o suporte à orientação a objetos. Legal? Ou seja, de uma forma simples ainda. A grande paixão que eu tenho pela linguagem Python é a simplicidade que você pode ver ao longo do tempo.

**[06:39]** Em cima disso, tem a famosa linguagem queridinha, que muita gente pensa que era uma linguagem muito nova, mas em 93, o Ruby começou a ser desenvolvido, lançado também em 95, utilizando os conceitos que foram trazidos do Smalltalk, trabalhando diretamente com orientação a objetos. O Ruby tem uma fundação forte, que tudo no Ruby, no final das contas, também é um objeto. E em 94, a gente teve o famoso livro, outro livro emblemático, que a gente usa de baixo do braço até hoje, tá? E na realidade é aquele livro de design patterns, da Gang of Four, né? Ou seja, os quatro caras, né?

**[07:28]** Pessoas que criaram esse livro catalogando diversos padrões. Esses padrões são utilizados até hoje, né? E muitos dos padrões que você trabalha provavelmente têm influência ou são padrões aí que a gente chama do GOF, né? Do Gang of Four, né? A gente tem os padrões que a gente chama do GOF, do Gang of Four. A gente tem os padrões criacionais, estruturais, comportamentais e tudo mais. E daí, em 1995, a Sun Microsystems popularizou de forma geral a orientação a objetos através da utilização do Java. O Java começou a ser criado antes de 95, mas o lançamento pela Sun, onde a gente teve esse barulho gigante do Java, começou a partir de 95.

**[08:15]** Então, né, e a gente sabe o quão, né, o Java contribuiu também pela expansão e a utilização das linguagens orientadas a objetos aí, né? Até hoje o Java está aí muito, mas muito forte. Legal? E, obviamente, quando a gente chega de 2000 para frente, nós começamos a ter aí cada vez mais contato com linguagens orientadas a objetos, né? Em 2000 a gente teve o C Sharp, a gente teve o Swift, que acabou substituindo, eu falei agora há pouco sobre o Objective-C, mas o Swift acabou substituindo, vamos dizer assim, escala também, focado extremamente forte na parte da orientação a objetos, em cima do Java e tudo mais, Kotlin também, então a gente consegue ver como que a orientação a objetos mudou completamente a forma de a gente trabalhar.

**[09:11]** E uma vez que nasce algo novo, em algum momento, padrões vão sendo criados, princípios vão sendo organizados. Padrões, por exemplo, como a gente teve catalogado ali no livro do Gang of Four. Mas da mesma forma como hoje a gente tem padrões não somente de programação, mas padrões arquiteturais, padrões, vamos dizer, enterprise. A gente tem diversos livros somente focados em padrões de forma geral. Então é muito comum padrões e boas práticas serem lançadas quando algo termina de se consolidar. E a orientação a objetos, de forma geral, é algo consolidado, logo a gente pode confiar em padrões e a gente pode confiar também, né, em boas práticas que estão sendo utilizadas ali faz muitos anos.

**[10:02]** Legal? Então, no final das contas, a gente tem que entender esses pontos. No próximo vídeo, eu vou falar alguns pontos importantes sobre a necessidade de a gente ter princípios claros para desenvolvimento de software e como que o Solid faz parte disso aí. Então, vamos nessa.

---

← [Um pouco de história](../m02-fundamentos/f413-m02-a02-um-pouco-de-historia.md) · [Necessidades de princípio de projetos de software](../m02-fundamentos/f413-m02-a04-necessidades-de-principio-de-projetos-de-software.md) →
