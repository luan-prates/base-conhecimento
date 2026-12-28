---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "SOLID Express"
modulo: "Solid"
aula: 5
titulo: "Interface Segregation Principle"
duracao: "05:57"
status: transcrita
conteudo_id: 7471
video_id: "9d8f7ad9-c6b0-485a-b876-41f3be1d8b8c"
temas: []
---

# Interface Segregation Principle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [SOLID Express](../f317-solid-express.md) › [Solid](f317-m01-solid.md)

← [Liskov Substitution Principle](../m01-solid/f317-m01-a04-liskov-substitution-principle.md) · [Dependency Inversion Principle](../m01-solid/f317-m01-a06-dependency-inversion-principle.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente chegou aqui num princípio que é bem simples de se entender, mas é extremamente importante você aplicar no dia a dia. E eu vejo muita gente pecando exatamente nesse ponto, ok? E o princípio que a gente vai falar agora é o famoso ISP, o Interface Segregation Principle, legal? Ou seja, o princípio da segregação das interfaces. O que isso significa? Vamos lá. Esse princípio fala o seguinte para a gente. Uma classe não é obrigada a implementar interfaces que ela não utilizará, ok? Então, o que acontece? Muitas vezes eu tenho uma classe, essa classe implementa uma interface, essa interface tem diversos métodos, ok? Logo, se você está implementando uma interface com diversos métodos, quando você criar sua classe, você vai ter que implementar esses métodos concretamente na sua classe. Mas o que acontece? Vamos imaginar que essa classe só vai usar dois desses métodos. O outro método está ali, você vai colocar um comentário embaixo, vai fazer alguma coisa para não utilizar porque você não vai precisar.

**[01:14]** E aí que é o grande, vamos dizer, erro nesse ponto. Você só vai implementar interfaces que a sua classe realmente vai usar. Se você, em algum momento, por exemplo, vai deixar de utilizar um método de uma interface que você vai implementar, o que você faz? Você cria uma interface somente com esse método, ou seja, você segrega essa interface para você conseguir trabalhar. Pode parecer um pouquinho confuso a forma como eu como estou fazendo porque eu não estou mostrando o código pra você mas com certeza assim que você vê o meu exemplo vai ficar muito mais claro aí pra você então vamos lá bom pessoal vamos lá seguinte eu tô aqui com o famoso exemplo do Rei Leão ainda aqui, legal?

**[02:09]** Mas nesse caso, o que eu tenho? Eu tenho uma interface chamada Movie, e essa interface tem que implementar dois métodos. O método Play e o método IncreaseVolume, legal? Então, vamos imaginar que agora eu vou criar minha classe do LionKing, tá? Então eu falo assim, ó, LionKing implement move. Perfeito. Daí, porque eu tô implementando essa interface, eu tenho que criar o método play e o método increaseVolume. Até aí, perfeito. Não tem nada de errado com isso. Mas o que acontece? Quando eu for fazer a mesma coisa com o Modern Times e eu implementar essa minha interface aqui, essa minha interface move, eu vou implementar normal o método play, mas esse método não vai ser utilizado.

**[03:02]** Por quê? Porque esse filme é mudo. Então, eu não tenho que implementar esse método não vai ser utilizado. Por quê? Porque esse filme é mudo. Então, eu não tenho que implementar esse método. Então, o que normalmente as pessoas fazem? Elas colocam, jogam uma exception ou deixam em branco o método para ele não fazer nada, simplesmente porque ele tem que implementar essa interface. Então, aí que está o problema. A classe Modern Times, em tese, ela não deveria ter que implementar um método à toa que ela não vai utilizar só para poder implementar essa interface aqui. Legal? E para a gente resolver esse problema, o que a gente vai fazer simplesmente? A gente vai segregar essa interface ficando esse método aí de lugar. Vamos ver aqui.

**[03:48]** Eu criei um arquivo aqui para a solution. Vamos lá. Olha só o que eu fiz. Eu criei uma interface chamada move e essa interface tem o método play. E o que eu fiz? Perceba que essa interface, diferente dessa, não tem mais o método increase volume. Olha só que interessante eu criei uma outra interface chamado de áudio control eo áudio control eu tenho método em crise volume então quando for por exemplo criar a classe do lion king eu vou falar implemente movie implemente áudio control E aí eu vou ter o play e o increase volume. Legal? Agora, no caso do modern times, eu vou implementar apenas move, porque eu não preciso do método increase volume.

**[04:36]** Logo, eu não preciso implementar. Então, se você perceber aqui, o que eu acabei fazendo? Eu segreguei, ou seja, eu tirei esse método de uma interface e criei uma outra interface somente com esse método. E agora eu posso utilizar quantas interfaces eu quiser aqui, mas eu não obrigo essa classe aqui a utilizar um método, a implementar um método que ela nunca vai utilizar. Então, esse princípio de segregação é muito sério, porque é muito comum você ter que implementar interfaces externas e essas interfaces, o que elas têm? Métodos que a sua classe não precisa e você acaba simplesmente ignorando. Deixa em branco lá o método. Mas, afinal de contas, o que é o certo, vamos dizer assim, você fazer?

**[05:22]** Você segrega essa interface em outras interfaces e aí você só implementa realmente os métodos que você precisa aí nesse caso, beleza? Então, essa é a ideia, criei duas interfaces, essa classe aqui implementa as duas, aqui ela só implementa uma porque ele não precisa ter o controle de volume. Simples assim, a gente fez uma segregação de interfaces aqui. Beleza? Um grande abraço pra você e até o nosso próximo vídeo.

---

← [Liskov Substitution Principle](../m01-solid/f317-m01-a04-liskov-substitution-principle.md) · [Dependency Inversion Principle](../m01-solid/f317-m01-a06-dependency-inversion-principle.md) →
