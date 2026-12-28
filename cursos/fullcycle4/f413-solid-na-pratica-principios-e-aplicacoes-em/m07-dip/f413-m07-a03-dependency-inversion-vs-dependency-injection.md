---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "DIP"
aula: 3
titulo: "Dependency Inversion vs Dependency Injection"
duracao: "04:39"
status: transcrita
conteudo_id: 15441
video_id: "b7a6116b-f241-45e4-8867-1b26385f041e"
temas: []
---

# Dependency Inversion vs Dependency Injection

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [DIP](f413-m07-dip.md)

← [Utilizando o DIP](../m07-dip/f413-m07-a02-utilizando-o-dip.md) · [Containers de Injeção de Dependência](../m07-dip/f413-m07-a04-containers-de-injecao-de-dependencia.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente mostrou aqui essa parte de inversão de dependência, dependency inversion, e como que isso acaba na realidade gerando uma confusão, porque o dependency inversion é um princípio do solid, tá? Mas normalmente a gente, provavelmente você já deve ter ouvido algo parecido com dependency injection. Então qual é a diferença de dependency inversion para dependency injection, tá? Então vamos lá, O dependency inversion principle, que é o DIP, ele foca na estrutura de dependências, ele define como as classes devem depender de abstrações e o objetivo dele é reduzir o acoplamento entre os componentes.

**[00:57]** O dependency injection, ele foca na implementação das dependências. Ele fornece mecanismos para injetar dependências. O objetivo dele é facilitar a modularidade. Então, o que eu posso dizer? Que o dependency inversion principle, ele é uma forma arquitetural de você mostrar que o seu programa tem que depender de abstrações. A classe de alto nível deve depender de abstrações. Já o Dependency Injection, que é o DI, ele é um padrão de implementar. Ou seja, o DI, que é o Dependency Injection, é uma técnica concreta, ou seja, é a técnica que eu uso para atender os objetivos do dependency inversion, tá?

**[01:48]** Então, o lance é, o dependency inversion é a estratégia, né? É a lógica que você tem que ter por trás pra você entender como funciona, como você deve trabalhar com o seu mecanismo, ou seja, é algo mais abstrato, é algo mais estratégico. Já no caso do dependency injection, é você tirando, saindo da estratégia e indo para a parte tática, indo para a parte mais prática, ou seja, agora que eu entendi o dependency inversion, eu vou trabalhar com um mecanismo agora que eu posso injetar dependências, tá? E o que é injetar dependência? Aqui nesse caso, a injeção da dependência, né, está aqui dentro no meu construtor.

**[02:37]** Legal? O que eu estou dizendo é que quando eu estou passando a minha dependência diretamente aqui, isso aqui é uma forma de dependency injection. Mas somente para você entender que o dependency injection não depende apenas de um construtor. Ele pode depender de um método. Eu poderia ter um método aqui chamado setDatabase, onde eu recebo um database interface. Logo, se eu dar um userservice.setDatabase, onde eu recebo um database interface. Logo, se eu dar um userservice.setDatabase, eu posso injetar nesse método o meu MySQL database. Então, entenda que injeção de dependência é você injetar qualquer dependência que uma determinada classe tem, mas não necessariamente a injeção disso vai acontecer somente pelo construtor.

**[03:33]** Então, isso aí é um ponto importante de você entender. Legal? No próximo vídeo, eu vou trazer um exemplo para você de injeção de dependência através de containers de injeção de dependência através de containers de injeção de dependência, tá? Que é uma prática muito comum com diversas linguagens de programação para facilitar no final das contas a criação de objetos já com a resolução de uma determinada dependência para que você não precise ficar criando uma árvore desse jeito. O user-server que recebe o MySQL Database. E, às vezes, o MySQL Database recebe parâmetros do MySQL Database. E os parâmetros do MySQL Database recebem outro parâmetro.

**[04:21]** Então, isso aqui começa a gerar uma árvore insustentável, porque você vai tendo a dependência da dependência da dependência e cada vez vai ficando mais complexo você até mesmo visualizar e estruturar o seu código. Então, no próximo vídeo, eu vou falar sobre isso com vocês. Beleza? Então, vamos nessa.

---

← [Utilizando o DIP](../m07-dip/f413-m07-a02-utilizando-o-dip.md) · [Containers de Injeção de Dependência](../m07-dip/f413-m07-a04-containers-de-injecao-de-dependencia.md) →
