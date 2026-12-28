---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "SOLID Express"
modulo: "Solid"
aula: 6
titulo: "Dependency Inversion Principle"
duracao: "10:19"
status: transcrita
conteudo_id: 7472
video_id: "77bcd50c-975b-440c-8540-c75a786c61b1"
temas: []
---

# Dependency Inversion Principle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [SOLID Express](../f317-solid-express.md) › [Solid](f317-m01-solid.md)

← [Interface Segregation Principle](../m01-solid/f317-m01-a05-interface-segregation-principle.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Finalmente a gente está chegando aqui no nosso último item do Solid, legal? Então a gente vai falar sobre o famoso D do Solid, que é o Dependency Inversion Principle, legal? Esse nome muitas vezes acaba assustando muita gente, tem gente que acha que não consegue entender, mas no final das contas ele é muito mais simples do que parece. O que esse camarada prega? Ele prega que você tem que depender de abstrações e não de implementações. Como assim? Quando a gente está falando em implementação, a gente está falando de uma classe concreta, ou seja, você dá um new class e você gera a classe, você gera o objeto dessa classe.

**[00:48]** Então, isso é uma implementação, ou seja, uma classe concreta nesse caso, é um objeto que é gerado através dessa classe. Uma abstração, nesse caso, é um modelo da nossa classe em si. Ou seja, quando ele fala para a gente depender de abstrações, é para a gente não ficar preso especificamente numa classe específica. E esse ali é o grande pulo do gato. E ao mesmo tempo, para que você não fique nessa história desse tipo de dependência, você tem que inverter a forma de como a sua classe pode depender de outras classes. Legal? Eu sei que falando assim pode parecer um pouco complexo, mas na realidade não é.

**[01:34]** Eu vou te mostrar um exemplo agora aqui e talvez no início você ache que não tem nada de errado. Então, vamos lá. não tem nada de errado. Então, vamos lá. Vamos lá, pessoal. Seguinte, eu tenho essa minha classe aqui chamada de Drama Category. Drama Category aqui e eu tenho uma classe chamada Movie aqui para mim. Nessa classe Drama classe drama category ela não tem nada aqui, mas ok. É somente simbólica pra gente entender. E nessa minha classe move, eu tenho name e category. E aqui eu tenho os getters e setters. Get name, set name. Get category, set category. E aqui nesse set category perceba que eu tô forçando aqui pra mim o tipo drama category pra eu garantir que toda vez que alguém for passar um parâmetro para esse meu setter, eu garantir que ele não coloque um outro tipo de objeto sem seu drama category.

**[02:37]** Até aí, beleza. Aparentemente tudo ok. Eu tenho aqui também um outro exemplo. Eu tenho drama category, eu tenho. Eu tenho o drama category, eu tenho o name, o category aqui normal, legal? E quando eu dou um get category, eu simplesmente instancio o drama category aqui também. Legal? É isso que eu estou fazendo. Algum problema? Em breve, também não. Não tem algo necessariamente muito errado aqui. Só que não. O que que acontece, pessoal? Se você perceber aqui, né, essa drama category, ela é uma classe, vamos dizer assim, é uma classe, é uma implementação específica pra uma categoria de drama, legal? E toda vez que eu dar um set category aqui, obrigatoriamente eu vou ter que passar essa classe como parâmetro.

**[03:30]** Especificamente essa classe. Se em algum momento eu criar lá uma categoria de comédia, de ação, ela não vai funcionar. Por quê? Porque eu criei um laço de dependência aqui para mim específica nessa classe. Ou seja, eu criei aqui uma dependência de implementação. Ou seja, eu estou dependendo da implementação dessa classe específica para essa minha classe funcionar. E da mesma forma, mesma coisa aqui. funcionar e da mesma forma mesma coisa aqui toda vez que o que chama um get categoria eu vou depender especificamente da implementação dessa classe drama categoria aqui pra mim isso nesse caso é muito ruim porque você cria um laço né uma um relacionamento tão forte um acoplamento tão forte, um acoplamento tão forte entre essas duas classes.

**[04:27]** E, no final das contas, a classe move que usa a categoria. E não é a categoria para usar move. Então, perceba como a ideia de dependência está errada. O move está dependendo da classe drama de uma forma muito expressiva aqui. Legal? E a ideia é a gente fazer o quê? Inverter como que essa dependência funciona. E ao mesmo tempo, não fazer a nossa classe move depender da implementação dessa classe. A gente consegue sim fazer a classe move depender de uma classe de categoria. Legal? Inclusive, podendo utilizar diversos tipos de categoria como drama comédia ação e etc legal deixa eu mostrar aqui pra você como é que a gente resolve esse problema aqui vamos lá eu tenho aqui uma interface que eu chamei aqui de categoria e eu criei uma classe aqui chamadoada Drama Category e implemento esse Category.

**[05:26]** Aqui, quando eu tenho a minha classe Move, olha a diferença que eu fiz. Eu criei um construtor aqui nesse caso e nesse construtor eu estou passando o Name e o Category aqui para mim. Mas essa Category não é a implementação da classe, que nem era o Drama Category. Ela é uma interface. Eu poderia ser uma classe abstrata aqui também. Mas perceba, nesse caso aqui, vai funcionar tudo ok. Por quê? Porque toda vez que eu precisar agora dar um new movie aqui, por exemplo, se eu classe assim, movie é igual a new movie, aqui para mim, eu poderia colocar o name e aqui eu posso colocar o new drama categoria.

**[06:12]** Eu não vou ter problema nenhum, ok? Por quê? Porque eu estou dependendo, essa minha classe aqui, ela está dependendo de uma abstração que nesse caso é a minha interface, ok? Ela não depende dessa classe em específico aqui. Então esse que é o grande pulo do gato. O segundo pulo do gato aqui nesse caso é que além dela depender dessa minha interface, dessa minha abstração nesse caso, o controle é invertido. Eu não estou dando um nil dentro de nenhum método. Eu simplesmente inverti o controle da dependência. Ou seja, eu faço a minha dependência na hora de instanciar meu objeto. E eu não instancio meu objeto dentro da minha classe.

**[07:03]** Ou não forço a minha classe a depender de uma classe concreta aqui também, ok? Então, isso aqui faz uma diferença danada. E da mesma forma como a gente pode trabalhar assim, né? Isso aqui é uma inversão de controle baseada no construtor, você pode fazer isso aqui também nos headers, por exemplo. baseada no construtor você pode fazer isso aqui também no dos caters por exemplo eu passo também a minha distração aquilo certo eu não vou ter problema nenhum em passar uma classe concreta aqui pra mim porque eu estou dependendo de uma administração eu não estou dependendo de uma drama categórias e chegar agora aqui eu criar aqui uma outra categoria ok, se eu criar uma categoria x category aqui para mim, eu posso colocar aqui, normalmente quando eu for criar meu objeto passar essa aqui no lugar de drama category, por quê? Porque tudo é category, e é aqui que é a grande certeza, legal?

**[08:04]** Então, essa que é a grande diferença. Todas as vezes, a minha dica que eu dou para você é a seguinte. Toda vez que você tem uma classe e você está dando mil objetos dentro de uma classe existente, provavelmente você está ferindo isso. Por quê? Você está criando um acoplamento muito forte. A sua classe pai vai estar dependendo da filha de uma forma muito simples. Dependendo da filha não, dependendo de um objeto de uma forma extremamente acoplada. E você não pode ter essa dependência. Joga isso para um construtor, joga isso para um método setter, mas sempre dependa da abstração e não dependa da classe concreta, porque senão você vai ficar preso somente nessa classe. de injeção de dependência, que ele fica como responsável de criar os objetos para você, passando as dependências ali no construtor ou da forma que for, para fazer essa inversão de controle e evitar que você fique dando nil dentro dos objetos.

**[09:20]** A minha regra que normalmente eu trabalho de cara é, você deu nil dentro de um objeto, dentro de uma classe, provavelmente você está criando um acoplamento extremamente alto, tem coisa errada por aí, liga o alarme e fica ligado no que você está fazendo. uma classe, uma dependência, sempre passe uma abstração dessa classe e não a classe direta para não depender, não criar esse acoplamento tão alto também. Beleza? Um grande abraço para você. Eu realmente espero que esses vídeos, apesar de bem curtos, sobre sólidos, ele tenha refrescado um pouco a sua mente e tenha dado alguns insights de como que você pode produzir um código melhor no seu dia a dia. Beleza?

**[10:09]** Um grande abraço para você e até o nosso próximo vídeo.

---

← [Interface Segregation Principle](../m01-solid/f317-m01-a05-interface-segregation-principle.md)
