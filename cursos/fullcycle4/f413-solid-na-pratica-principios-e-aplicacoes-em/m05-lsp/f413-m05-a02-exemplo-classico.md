---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "LSP"
aula: 2
titulo: "Exemplo clássico"
duracao: "07:09"
status: transcrita
conteudo_id: 15431
video_id: "b94cd1df-8592-4f43-aa23-720888c07727"
temas: []
---

# Exemplo clássico

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [LSP](f413-m05-lsp.md)

← [LSP e Barbara Liskov](../m05-lsp/f413-m05-a01-lsp-e-barbara-liskov.md) · [Dados financeiros de um usuário](../m05-lsp/f413-m05-a03-dados-financeiros-de-um-usuario.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos nessa aqui falar do LSP, o Lyskov Substitution Principle Eu tenho que admitir para vocês que eu não sou muito fã de ficar dando exemplos muito bobinhos Como o pássaro voa, o gato mia e todas aquelas coisas quando a gente está aprendendo orientação a objetos Mas esse exemplo aqui é um exemplo bem clássico inclusive que o Uncle Bob ele dá muito, eu tive a oportunidade de fazer mentorias com o Uncle Bob, ele também deu aulas no nosso MBA na Full Cycle e ele traz esse exemplo, apesar de ser um exemplo bobo, ele é um exemplo claro de quebra da substituição de Liskov, porque a gente tem alguns entendimentos que acabam sendo um pouco errôneos, tá?

**[00:51]** E a primeira coisa que você tem que pensar, aqui ele dá um exemplo de um quadrado e de um retângulo, tá? E todo mundo sabe que um quadrado é um tipo de retângulo, ok? Então, no mundo real, a gente sabe que um quadrado é um tipo de retângulo. Ok? Então, no mundo real, a gente sabe que todo quadrado é um retângulo. Ele tem quatro lados. E quando a gente aprende a trabalhar com orientação a objetos, a gente tem sempre aquela definição, né? Que se uma classe estende de outra classe, logo, elas conseguem ser, de forma geral, do mesmo tipo. Como assim? Se o meu quadrado está estendendo um retângulo, significa que ele também é um retângulo. Mas, na prática, quando a gente está falando em comportamento e orientação a objetos, não é muito assim que as coisas acontecem.

**[01:46]** Então, não é porque no mundo real que um retângulo, um quadrado é um retângulo, que na orientação a objetos, isso vai representar a mesma coisa. E vamos falar sobre isso. Eu acho que é um exemplo bem claro e depois a gente vai para alguns exemplos mais realistas. Então, vamos lá. Qual é a ideia básica de um retângulo? Ele tem uma largura e ele tem uma altura. Então se você olhar aqui no meu retângulo, eu tenho para eu setar as dimensões. Então eu passo largura e eu passo a altura. E aqui eu dou um set aqui para mim. Para eu pegar a área, eu simplesmente multiplico a largura pela altura. Perfeito, não tem discussão. Agora, o que acontece aqui é o seguinte, o retângulo obrigatoriamente tem uma largura e uma altura por um único motivo, porque tanto a largura quanto a altura deles podem ser diferentes.

**[02:43]** Porque tanto a largura quanto a altura deles podem ser diferentes. No caso do quadrado, a largura e a altura são sempre os mesmos, por isso que ele é um quadrado. Então aqui no construtor, o que a gente começa a fazer? Ao invés de passar uma largura e uma altura, a gente vai passar o tamanho do retângulo. Legal? E daí, para facilitar a nossa vida eu dou um super size size ou seja, o que eu estou querendo dizer aqui é que eu estou populando tanto a minha largura como a minha altura com os mesmos tamanhos e também faz sentido porque eu estou populando esses dois atributos porém, o que acontece aqui nesse momento? Quando eu tenho o meu método setDimensions e eu tenho a largura e a altura, nesse momento eu posso passar um valor pra altura e um valor pra largura.

**[03:39]** Porém, quando nós temos isso dentro de um quadrado, se eu passar esses dois valores diferentes, eu vou receber uma exception para dizer que, para um quadrado, a largura e a altura devem ser iguais. Eu não sei se você consegue perceber, mas isso aqui faz a gente violar o contrato. Por que isso faz a violar? Porque o comportamento de um programa que vai utilizar o retângulo, ele espera que toda vez que eu setar dimensões e pegar uma área, por exemplo, eu vou ter um resultado. Agora, no caso do meu quadrado, caso algum programa vá utilizar do meu quadrado, caso algum programa vá utilizar esse meu quadrado aqui, esse meu square, se eu passar valores diferentes nas minhas dimensões, eu vou receber uma exception.

**[04:39]** E esse programa que está utilizando, ele não está esperando isso. Ele sempre vai esperar que eu não vou ter qualquer tipo de problema nesses sete dimensions. Por quê? Porque é o comportamento padrão do meu retângulo. Então, o square não pode se comportar de forma diferente do meu retângulo. Ele é simples assim. Isso aqui está fazendo a violação como a gente conhece. Então, se o programa que vai utilizar o quadrado se comportar, falar, poxa, de onde está vindo esse exception aqui? Pronto, ferrou. Basicamente, é isso que está acontecendo. Então, qualquer coisa que mude o comportamento do programa que vai utilizar a classe pai, quando ela é substituída pela filha, a gente está tendo essa quebra de Liskov.

**[05:28]** Legal? Então, apesar de eu estar passando o método, estou implementando a mesma coisa, eu estou implementando os mesmos parâmetros, se o meu comportamento é diferente, deu ruim. Agora, uma outra coisa aqui interessante é que, nesse nosso caso, uma outra coisa aqui interessante é que nesse nosso caso, a gente consegue ver essa falha acontecendo, ó. Eu tenho uma função pra eu dar um resize num retângulo, eu vou passar um retângulo, vou dar um set dimensions e eu vou pegar a área. Se eu fizer a mesma coisa com o meu quadrado, né? Eu crio o meu quadrado, eu vou fazer um resize aqui no meu quadrado, eu crio o meu quadrado, eu vou fazer um resize aqui no meu quadrado, eu vou ter um erro. Por quê? Porque simplesmente o comportamento é diferente. Então, essa nossa função aqui, que é o programa que está chamando, ela não vai ter o mesmo comportamento. E é isso que é a famosa quebra do princípio da substituição de Liskov.

**[06:26]** Assim, eu acredito que é bem claro e transparente esse exemplo, tá? Eu espero que você tenha entendido isso que eu tô colocando aqui pra você. Qual é o problema? É que no dia a dia a gente não tem quebras tão óbvias do LSP aqui eu acredito que ficou bem óbvio pra você, né? o 7 dimensions, ele vai ter um comportamento diferente de um quadrado pra um retângulo, mas e no dia a dia, quando a gente tem diversos exemplos de código, como que eu consigo perceber e entender essas nuances então é isso que a gente vai ver aí nos próximos vídeos, vamos nessa pessoal

---

← [LSP e Barbara Liskov](../m05-lsp/f413-m05-a01-lsp-e-barbara-liskov.md) · [Dados financeiros de um usuário](../m05-lsp/f413-m05-a03-dados-financeiros-de-um-usuario.md) →
