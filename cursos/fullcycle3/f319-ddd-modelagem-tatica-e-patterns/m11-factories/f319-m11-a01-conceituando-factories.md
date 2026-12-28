---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Factories"
aula: 1
titulo: "Conceituando Factories"
duracao: "07:25"
status: transcrita
conteudo_id: 7818
video_id: "259ee43a-2a90-4b17-ab88-88ffe9189e1e"
temas: []
---

# Conceituando Factories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Factories](f319-m11-factories.md)

← [Modularizando a camada de infraestrutura](../m10-modulos/f319-m10-a03-modularizando-a-camada-de-infraestrutura.md) · [Dinâmica](../m11-factories/f319-m11-a02-dinamica.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, nesse capítulo aqui, a gente vai falar sobre Factories, né? E como essas Factories, elas conseguem nos ajudar, principalmente quando a gente está falando aí no contexto de Domain Driven Design, tá? Então, vamos lá, vamos entender o que são as Factories, tá? Como que elas são usadas e daí a gente vai programar, desenvolver tudo isso aparado aí na prática, para que você entenda de uma forma melhor, beleza? Então, vamos lá, meu povo, seguinte, vamos lá, desloque a responsabilidade de criar instâncias de objetos complexos e agregados para um objeto separado, ou seja, a gente quando quiser criar um novo objeto ou um agregado inteiro, ao invés de a gente ficar tentando criar isso de forma mais manual, vamos dizer assim, a gente pode ter um objeto separado que faz exatamente isso, cria esses agregados e objetos complexos pra gente, né?

**[01:16]** Ou seja, aqui ele fala, desloque a responsabilidade de criar instâncias e objetos complexos agregados para um objeto separado, que pode não ter responsabilidade no modelo de domínio, mas ainda faz parte do design do domínio. O que ele quer dizer aqui nesse ponto, né? Ou seja, uma Factory, no final das contas, ela vai ajudar a gente a criar objetos complexos agregados, ou seja, ela vai ter essa responsabilidade, mas ela não faz parte do modelo de domínio. Por quê? Porque não é a Factory que está sendo modelada, o que está sendo modelada são os agregados, as entidades, os velhos objetos, então o que acontece? A Factory tem um papel nesse processo, ou seja, ela faz parte do design do domínio, mas ela não faz parte do modelo de domínio. Agora, tem um ponto bem interessante aí, quando a gente está falando em relação à parte das Factories, que é o seguinte, toda vez que a gente quer criar um novo agregado, um novo objeto, o nome, essa chamada que a gente faz para uma Factory, ela também tem que ser expressiva, ela também tem que conhecer ao nosso modelo de domínio, então se eu quero criar um novo produto, a minha Factory vai ter um método CREATE, se eu quiser fazer um agendamento, e para eu fazer um agendamento eu preciso ter uma Factory, então não é que necessariamente eu vou criar um agendamento, eu vou, por exemplo, nesse momento eu vou realizar um

**[02:57]** agendamento, então a gente tem que tomar cuidado com esses pontos aí. Então vamos lá, forneça uma interface que encapsule toda a criação complexa, que não exija que o cliente faça referência às classes concretas dos objetos que estão sendo instanciados, então o que ele está querendo dizer aqui? A Factory, ela vai ser exatamente um objeto que a gente não vai precisar conhecer implementações do objeto concreto que a gente vai criar, então vou imaginar que a gente vai criar um novo produto, eu não preciso saber o que vai no construtor, todos os detalhes, qual é o tipo de produto, não, eu não preciso saber a ordem que os dados estão sendo entrando, basicamente eu sei os dados de entrada e toda a complexidade na hora de criar esse objeto vai ser responsabilidade da Factory, legal?

**[03:50]** CRIE AGGREGATE, cria agregados inteiros de uma única vez, reforçando suas invariantes, ou seja, muitas vezes para a gente criar um agregado, o agregado envolve um monte de entidade, ele pode envolver um monte de velho object e a gente, para criar isso, a gente tem que dar um, por exemplo, uma nova ordem, mas para botar, criar essa ordem eu tenho que criar um novo item, mas para eu criar um novo item eu preciso criar um cliente, para eu criar um cliente eu preciso criar um produto, para eu ativar um cliente eu tenho que ter um address, então toda essa complexidade, o cliente final, quem vai instanciar não precisa saber, então somente de você passar dados para a Factory, ela vai se virar, vai criar esses dados para que o nosso agregado esteja coeso, não tenha nenhum furo nele, ou seja, ele vai reforçar as suas invariantes, porque esse cara, ele não vai mudar internamente baseado na estrutura que ele está, ok? Ele só vai ter mudanças ou qualquer coisa desse tipo, se você chamar, fizer chamadas de comportamento, ou seja, trabalhar com os métodos diretamente que esse cara provê, maravilha? Então essa ideia de Factories, galera, ela cria um objeto, no final das contas é isso aí, inclusive Factory é um design pattern criacional e quando você olha lá no livro do Eric Gama e etc, etc, a Gang of Four, você vai perceber exatamente isso, bacana?

**[05:32]** Agora, a grande sacada é que você consegue utilizar esse design pattern de Factories, que ele é bem antigo, no contexto do Domain Driven Design para nos ajudar a criar, de uma forma ou de outra, novos objetos e que façam sentido para o nosso domínio, legal? Agora, lembrando, pessoal, que quando a gente está criando uma Factory, utilizando esses design patterns, normalmente quando a gente fala de Factory, a gente pode ter dois patterns diferentes, a gente pode ter o Factory Method ou a gente pode ter uma Abstract Factory, qual que é a principal diferença entre esses dois caras? Um Factory Method, basicamente, você vai ter um método que faz uma chamada e essa chamada, ela vai criar esses objetos aí para a gente, normalmente esses objetos, eles possuem uma interface comum e pelo fato dele ter essa interface comum, você consegue passar regras ali para aquela Factory, para que ela consiga fazer aquela criação, já a Abstract Factory, ela nos ajuda a tomar decisões para fazer a criação de famílias, vamos dizer assim, de objetos. O nosso ponto não é ficar estudando com detalhes esses patterns, normalmente quando a gente está falando de Factories no DDD, na maioria das vezes a gente está falando de Factory Method, ou seja, um método que represente a linguagem do domínio para que nós possamos criar objetos complexos, legal? No próximo vídeo, a gente vai ver aqui no final das contas, uma imagem que eu tirei inclusive aqui do livro do Evans, para que a

**[07:15]** gente consiga entender um pouco melhor essa dinâmica e depois a gente vai para o mão na massa, beleza? Então um grande abraço e até o nosso próximo vídeo.

---

← [Modularizando a camada de infraestrutura](../m10-modulos/f319-m10-a03-modularizando-a-camada-de-infraestrutura.md) · [Dinâmica](../m11-factories/f319-m11-a02-dinamica.md) →
