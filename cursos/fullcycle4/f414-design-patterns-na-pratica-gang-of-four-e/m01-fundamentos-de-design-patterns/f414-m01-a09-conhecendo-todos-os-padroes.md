---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Fundamentos de design patterns"
aula: 9
titulo: "Conhecendo todos os padrões"
duracao: "06:28"
status: transcrita
conteudo_id: 15509
video_id: "816877bd-9580-4be0-9641-ec96ee3d9473"
temas: []
---

# Conhecendo todos os padrões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Fundamentos de design patterns](f414-m01-fundamentos-de-design-patterns.md)

← [Quando utilizar design patterns](../m01-fundamentos-de-design-patterns/f414-m01-a08-quando-utilizar-design-patterns.md) · [Fundamentos do Singleton](../m02-padroes-criacionais/f414-m02-a01-fundamentos-do-singleton.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora chegou na nossa lista completa de design patterns. É isso mesmo. Chegou o grande momento de você conhecer todos. Isso não significa que nesse curso a gente vai implementar todos. Existem design patterns que eu tenho, sei lá, 25 anos de carreira e eu nunca utilizei porque nunca fez sentido pra mim em alguns momentos, tá? Mas de forma geral, nós temos 5 padrões criacionais, 7 padrões estruturais e 11 padrões comportamentais. Criacionais. Singleton. Ele vai criar uma única instância pra garantir que você não vai sair instanciando objeto demais pra manter um mesmo estado. Factory Method. Você consegue criar de uma forma mais flexível objetos, não tendo a preocupação de como aquele objeto é criado.

**[00:51]** Você apenas cria uma fábrica e você sai utilizando. Builder, você consegue ir otimizando e escolhendo como o seu objeto vai sendo criado. O prototype, você cria um protótipo, clona aquele protótipo para você ter aquele objeto. Abstract factory, é um padrão muito bacana de ser utilizado, principalmente quando você precisa criar objetos de uma vez, mas com famílias diferentes, tá? A gente vai chegar lá, a gente vai falar do Abstract Factory, só pra você saber. Adapter, né? Ou seja, eu tenho diversos componentes que tem interfaces diferentes e eu preciso criar uma camada pra eu abstrair, né? Bridge, ele vai criar uma separação abstrata entre a implementação. O Composite, né? Ele vai ajudar a gente tratar, na realidade, objetos, tá?

**[01:43]** Individuais, mas que você consegue compor esses objetos ali em outros grupos. Decorators é um padrão bem legal. Você consegue fazer com que um comportamento vá sendo adicionado. Um comportamento não. Você consegue ir criando camadas em cima dos componentes que você vai criando, ou seja, ele sempre você sempre vai podendo aumentar a complexidade da estrutura e dos recursos que um objeto vai ter façade, basicamente você cria uma fachada pra que quem esteja de fora não precise entender a complexidade da sua implementação por dentro o flyweight é uma forma de você colaborar pra compartilhar objetos.

**[02:31]** Nós temos também aí os comportamentais. E aí a gente vai longe. Tem o chain of responsibility que ele consegue trazer as responsabilidades, trazer e coordenar essas responsabilidades entre os objetos, o command basicamente você executa operações baseadas num objeto e você fazendo isso você acaba simplesmente não se preocupando com o efeito colateral daquilo no momento que o comando é gerado a gente tem o interpreter que vai ajudar a gente a criar padrões pra que o nossoando é gerado, a gente tem o interpreter, que vai ajudar a gente a criar padrões pra que o nosso software consiga processar, a gente tem o iterator, até o iterator é um padrão bem utilizado pra você conseguir iterar, né, em elementos, e aí você pode ter regras diferentes dessas iterações, tá, pra você conseguir acessar item por item, o mediator, onde a gente consegue fazer comunicação entre objetos de uma forma abstraída.

**[03:31]** É um padrão extremamente utilizado. Eu utilizo bastante o mediator. A gente tem o memento também, que ele vai conseguir pegar o estado interno de um objeto. A gente tem o observer observer que ele é muito importante muitas vezes você está utilizando por exemplo o mediator que você consegue fazer um objeto se comunicar, mas ao mesmo tempo você manda um command e esse comando ele vai ser vai mudar o estado de um objeto que está sendo observado por exemplo para um padrão observer. A gente tem o state, onde a gente muda o comportamento de algo quando o estado daquele objeto muda. A gente tem o strategy, que faz com que a gente consiga fazer com que componentes diferentes sejam utilizados de acordo com o que você precisa.

**[04:24]** A gente tem o template method, que a gente consegue criar uma espécie de um template, uma espécie de formato de trabalho para um algoritmo específico. E a gente tem o visitor, para que a gente consiga criar operações que vão estar dentro, vamos dizer assim, de uma estrutura pré-definida ali de objetos. Então, assim, são bastante padrões e, novamente, como eu disse, se você perceber, quase tudo que a gente desenvolve no software, de alguma forma, esses padrões vão se encaixar. O grande ponto é você ter o discernimento de dizer, será que eu preciso utilizar um command, um observer, um mediator para acompanhar a mudança de estado de um único objeto dentro da minha aplicação?

**[05:17]** Ou seja, talvez não faça sentido, mas quando você tem algo que é executado e que acaba gerando diversos efeitos colaterais para diversas áreas de domínio dentro do seu próprio projeto, talvez isso seja bastante adequado. Então, você tem que tomar muito cuidado na hora de escolher e o problema tem que estar muito latente para você chegar e falar, vamos implementar essa parada. Porque, por exemplo, se você vai implementar um mediator, cara, ele vai mudar completamente a forma de como você vai se comunicar dentro do seu próprio projeto se você usar o command, mesma coisa então tome muito cuidado e eu espero que esse curso ele consiga realmente dar mais clareza e trazer inclusive esses níveis de ponderação, fechou?

**[06:04]** então tá aí, né? Quais são os nossos patterns que nós vamos entender ao longo dessa jornada? É importante você entender essa lista. Obviamente, a gente vai trabalhar em cima dos mais populares, dos que eu acredito que mais vão caber, vamos dizer, nesse momento do desenvolvimento de software aí, nos dias de hoje. Um grande abraço e vamos seguir em frente aí.

---

← [Quando utilizar design patterns](../m01-fundamentos-de-design-patterns/f414-m01-a08-quando-utilizar-design-patterns.md) · [Fundamentos do Singleton](../m02-padroes-criacionais/f414-m02-a01-fundamentos-do-singleton.md) →
