---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "SOLID Express"
modulo: "Solid"
aula: 2
titulo: "SIngle Responsibility Principle"
duracao: "06:19"
status: transcrita
conteudo_id: 7468
video_id: "8da70492-8835-4d96-a026-362496d95f99"
temas: []
---

# SIngle Responsibility Principle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [SOLID Express](../f317-solid-express.md) › [Solid](f317-m01-solid.md)

← [Introdução ao SOLID](../m01-solid/f317-m01-a01-introducao-ao-solid.md) · [Open Closed Principle](../m01-solid/f317-m01-a03-open-closed-principle.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Então agora a gente vai iniciar exatamente com a nossa primeira regrinha, né? O S do SOLID, pra gente entender um pouco mais sobre esse princípio, legal? Então esse princípio ele é chamado sobre o Single Responsibility Principle ou o princípio da responsabilidade única. O que que isso significa? Vamos lá. Responsabilidade única. O que isso significa? Vamos lá. Seguinte, isso significa que uma classe, ela deve ter apenas uma responsabilidade. Legal? Ou seja, é o princípio da responsabilidade única. A nossa classe, ela não pode ter responsabilidade, ela não pode fazer coisas a mais do que ela foi criada para fazer.

**[00:52]** Quando você começa a colocar muita coisa para fazer na nossa classe, na classe que a gente está criando, simplesmente significa que você está ferindo esse princípio e começando a complicar a forma como você trabalha com orientação a objetos. Então, uma forma simples, inclusive, de você saber se você está ferindo, vamos dizer, esse princípio, essa regra, esse mandamento, vamos dizer assim, é que uma classe deve ter um e apenas um motivo para mudar. O que isso significa? Se você tiver mais de um motivo para mudar ou fazer qualquer alteração nessa classe, simplesmente significa que provavelmente essa classe tem mais de uma responsabilidade. Esse aí é o grande ponto.

**[01:38]** Eu trouxe aqui um exemplo muito simples de SOLID, baseado no srp no single responsibility principle que eu gostaria de compartilhar aqui pra você e eu quero te mostrar exatamente como você não deve criar uma classe e eu vou mostrar pra você o porquê que essa classe provavelmente ela está ferindo essa regra aqui esse f do nosso solid então vamos lá! Bom pessoal, seguinte, eu estou aqui no meu projeto, se você perceber aqui, eu criei uma passinha para cada item do SOLID, legal? E eu deixei aqui o SRP, que é o nosso primeiro princípio, que eu quero compartilhar agora aqui com você. Vamos lá. Primeira coisa então, vamos lá, eu tenho aqui uma classe chamada de Course, legal? Essa classe, ela tem alguns atributos aqui para mim. Então ela tem o Name, o Categoria, a Descrição, né? Está uma maravilha a misturança de inglês com português, mas tudo bem.

**[02:45]** Aí o que acontece? Quando chega aqui, você vai perceber que eu tenho um método chamado de connection, que supostamente ele deve se conectar aqui com o banco de dados. Aí, se você perceber, eu tenho também aqui nessa classe de categoria, de curso, eu tenho aqui um método para eu criar uma categoria desse curso, porque eu tenho aqui um atributo de categoria. Eu tenho também um atributo para eu criar um novo curso. Eu tenho também um atributo para eu pegar o nome do curso. Então, se você começar a perceber eu comecei a misturar aqui as responsabilidades que essa classe seria se você olhar essa classe ela deveria ser provavelmente uma entidade provavelmente uma entidade anêmica ok somente com getters e setters mas se você olhar aqui agora ela tem responsabilidade de criar conexão com o banco de dados, ela tem responsabilidade de persistir dados e também de mudar a propriedade, o valor das propriedades dessa classe.

**[03:54]** Então, perceba como a gente acaba tendo, vamos dizer assim, responsabilidade demais. Então, eu acredito que talvez minha opinião pessoal tá isso não é uma verdade absoluta que esse princípio da responsabilidade única é um dos princípios mais simples se você comparar com os outros de você perceber que você está ferindo porque toda vez que você tiver que fazer uma modificação essa modificação pode impactar em mais lugares da mesma classe então isso significa que você tiver que fazer uma modificação, essa modificação pode impactar em mais lugares da mesma classe. Então isso significa que ela tem mais de uma responsabilidade. Então fica muito claro, você começa a perceber que a sua classe está ficando muito grande, está tendo muitas regras, ela está fazendo muita coisa, provavelmente vale a pena você olhar se ela não está ferindo esse princípio.

**[04:42]** Ela realmente tem uma única responsabilidade? se ela não está ferindo esse princípio, ela realmente tem uma única responsabilidade, aqui nesse caso, por exemplo, eu poderia ter uma entidade anêmica de curso mesmo, e somente com getters e setters, eu poderia ter uma entidade de categoria, onde eu poderia adicionar uma categoria nesse curso, e eu poderia ter, por exemplo, um repositório que faz a conexão com o banco de dados e persiste o valor dessas minhas classes aqui que eu acabei de criar. Então, isso seria uma solução simples para você simplesmente resolver esse problema de deixar toda a responsabilidade dentro de uma classe. Imagina que bagunça seria se cada classe você tivesse que instanciar uma conexão com o banco de dados.

**[05:29]** Obviamente que eu coloquei para forçar e para provocar, para extrapolar um pouco mais, para mostrar como esse, vamos dizer assim, esse princípio está sendo violado, mas você deve saber que se você uma vez já criou uma classe e ela fazia mais de uma coisa, tá? Então, provavelmente você sabe disso. Quando você olha, você começa a perceber o comportamento, você começa a se ligar. Será que ela não está fazendo alguma coisa de mais do que ela deveria estar fazendo? Então, essa é a ideia do nosso SRP, beleza? Então, até o nosso próximo vídeo, onde a gente vai ver mais aí um carinha do Solid, que é o O do Solid, beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Introdução ao SOLID](../m01-solid/f317-m01-a01-introducao-ao-solid.md) · [Open Closed Principle](../m01-solid/f317-m01-a03-open-closed-principle.md) →
