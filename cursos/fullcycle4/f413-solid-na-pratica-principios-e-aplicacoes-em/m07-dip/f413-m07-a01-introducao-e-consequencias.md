---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "DIP"
aula: 1
titulo: "Introdução e consequências"
duracao: "07:01"
status: transcrita
conteudo_id: 15439
video_id: "8c3c2d5c-862c-4fda-bce4-88db858b564e"
temas: []
---

# Introdução e consequências

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [DIP](f413-m07-dip.md)

← [Segregação da segregação](../m06-isp/f413-m06-a05-segregacao-da-segregacao.md) · [Utilizando o DIP](../m07-dip/f413-m07-a02-utilizando-o-dip.md) →

## Transcrição

**[00:00]** e agora pessoal, a gente está indo aqui no nosso último princípio do SOLID, que é o D do SOLID que é o Dependency Inversion Principle, o famoso DIP e o que ele diz esse princípio, ele fala que as classes de alto nível não devem depender de classes de baixo nível em vez disso, ambas devem depender de abstrações. Isso permite que o código seja mais flexível e fácil de testar. Então, toda vez que eu escuto esse princípio, ele parece mais difícil de entender do que na realidade ele é. Porque a primeira coisa que vem na nossa mente é o que significa classes ou componentes de alto nível não devem depender de baixo nível.

**[00:52]** O que é alto nível e o que é baixo nível, tá? Uma coisa que eu acho interessante do Solid, né? Que ele traz uma forma conceitual de como utilizar orientação a objetos. A orientação a objetos, se você perceber, ela é transparente, é muito claro o que a gente tem, né? A gente tem contratos, a gente pode estender utilizando os contratos, a gente tem os métodos, as propriedades, e no final das contas, o Solid, ele apenas acaba guiando a gente tem os métodos, as propriedades, e no final das contas o Solid apenas acaba guiando a gente para isso. Então quando a gente começa a olhar Dependency Inversion Principle, a gente fala, nossa, deve ser muito louco isso aí de classe de alto nível, de baixo nível, o que será que ele quer dizer com isso?

**[01:41]** Deve ser muito diferente esse código. Mas na realidade, a forma de implementação disso é como se fosse mais velho do que andar para frente. Então vamos falar sobre esse princípio aqui e entender ele mais na prática aqui para a gente. Então é o seguinte, alto nível versus baixo nível. Primeira coisa que a gente precisa fazer é entender isso. Então antes de entender inversão de dependência, é importante compreender a diferença entre módulos de alto e baixo nível. Então, o que é um módulo de autonível? Ele contém regras de negócio mais abstratas que orquestram funcionalidades do sistema, por exemplo. Então, o user service aqui para a gente é uma classe de alto nível, que nesse caso tem uma dependência forte com uma classe do MySQL Database. E o MySQL Database para a gente aqui é uma classe de baixo nível.

**[02:38]** Então, o que significa? O alto nível utiliza o baixo nível. Então, sempre quando uma classe precisa usar outra, significa que a que está sendo usada é uma classe de baixo nível e a que vai utilizá-la é a classe de alto nível. Ou seja, pensa numa hierarquia. Quem sempre vai utilizar alguém, sempre vai ser de alto nível e sempre quem é de baixo nível é quem está sendo utilizado. Então, a ideia é que se eu tenho uma classe, e dentro dessa classe eu tenho que dar um new, significa que a classe de cima, que está recebendo um novo objeto, é a classe de alto nível, e a classe que está sendo criada, implementada dentro dessa outra, ela é a classe de alto nível, e a classe que está sendo criada, implementada dentro dessa outra, ela é a classe de baixo nível.

**[03:30]** Então, nesse caso aqui, olha que interessante. Eu tenho um user service que precisa aqui de um MySQL database, e no meu construtor, eu estou dizendo aqui, meu construtor, meu database, é igual ao new MySQL database. Então, se você perceber dizendo aqui, meu construtor, meu database é igual new MySQL database. Então, se você perceber agora aqui, eu estou dizendo que a minha classe de user service, ela depende diretamente do meu MySQL. Ou seja, eu tenho uma dependência muito forte. ou seja, eu tenho uma dependência muito forte, e o problema é que, a partir de hoje, nesse caso aqui, o user service vai ter que utilizar para sempre o meu MySQL.

**[04:17]** Ele nunca vai poder usar o Postgres, por quê? Porque ele está implementando apenas a classe do MySQL, ou seja, ela depende diretamente de uma classe de baixo nível. O que o princípio do dependency inversion é fazer com que a gente não tenha essa dependência forte. Porque o meu MySQL database é uma classe de baixo nível. Ou seja, ela possui uma implementação muito específica. E o meu User Service está tão colado com essa classe que não tem mais jeito aqui nesse caso. Eu tenho um acoplamento muito forte. E o problema, além disso, pessoal, não é apenas eu ter o acoplamento.

**[05:07]** O acoplamento aqui é horrível. Porém, eu tenho um problema ainda pior caso eu vá testar esse software. Por quê? Porque agora eu não consigo mais testar o meu user service de forma isolada do meu MySQL database. Por quê? Porque dentro do meu construtor eu estou já inicializando o meu MySQL database. O que isso significa? Que eu posso até criar testes para o meu user service. Mas se do outro lado do programa alguém cometer um erro no MySQL Database, o teste do meu user service vai ser comprometido. Porque uma vez que o meu user service depende do MySQL Database, ele depende também do comportamento do MySQL Database.

**[06:02]** Então a testabilidade disso aqui acaba sendo muito, mas muito ruim mesmo. Então, isso aí acaba mudando muito a forma de como a gente trabalha. E então, a dica que eu dou aqui para você é a seguinte, tá? Todas as vezes que você ver uma classe dando new objeto dentro de outra classe pique de orelha em pé, isso aí é um cheiro ruim é um cold smell porque uma classe dando um new dentro da outra por padrão você já vê um acoplamento muito forte e por padrão você sabe vê um acoplamento muito forte, e por padrão você sabe que você vai ter problema de testabilidade.

**[06:49]** E no próximo vídeo a gente vai dar aqui exemplo de como que a gente pode evitar esse tipo de situação. Então, vamos nessa!

---

← [Segregação da segregação](../m06-isp/f413-m06-a05-segregacao-da-segregacao.md) · [Utilizando o DIP](../m07-dip/f413-m07-a02-utilizando-o-dip.md) →
