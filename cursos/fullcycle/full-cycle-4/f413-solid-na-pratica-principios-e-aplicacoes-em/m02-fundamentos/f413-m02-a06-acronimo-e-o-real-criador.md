---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "Fundamentos"
aula: 6
titulo: "Acrônimo e o real criador"
duracao: "07:37"
status: transcrita
conteudo_id: 15378
video_id: "eebc6ef6-f103-4516-9f21-d183a88bd4fe"
temas: []
---

# Acrônimo e o real criador

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [Fundamentos](f413-m02-fundamentos.md)

← [Origem do SOLID](../m02-fundamentos/f413-m02-a05-origem-do-solid.md) · [Entendendo de verdade o SRP](../m03-srp/f413-m03-a01-entendendo-de-verdade-o-srp.md) →

## Transcrição

**[00:00]** bom pessoal, como eu falei pra vocês no vídeo anterior né, Uncle Bob ele consegue fazer muita coisa legal juntando a ideia de diversas pessoas né, e os princípios do Solid eles vieram exatamente aí então, somente pra deixar claro, o Solid ele não foi inventado pelo Uncle Bob, são contribuições de diversas pessoas que acabaram criando ideias ou um princípio ou uma forma de olhar algo e ele conseguiu pegar essas diversas perspectivas. Então, um ponto importante aí, por exemplo, a gente tem um princípio que é chamado de LSP, o Liskov Substitution Principle, o princípio de substituição de Liskov, que, no final das contas, foi criado pela Barbara Liskov.

**[00:52]** E, inclusive, pelo menos até no momento que eu estou gravando esse vídeo, a Barbara Liskov ainda é viva. A gente tem aí o próprio Bertrand Meyer, que teve aquela obra extremamente importante e emblemática pra ajudar a consolidar a orientação a objetos. E um dos princípios que a gente mais utiliza, inclusive na orientação a objetos, na orientação a objetos e no Solid, no final das contas, é o OCP, né? O Opened Closed Principle, né? Ou seja, o princípio do aberto e fechado. Então, se você começar a perceber, muitos princípios ali do Solid, eles vieram de outras pessoas, inclusive de como que as coisas conseguem ser arquitetadas, organizadas, relacionadas e tudo mais.

**[01:40]** Então, a ideia desses princípios do Solid é simplesmente fazer com que os principais sintomas que fazem com que o software envelheça muito rápido e ele vire um momento algo caótico, né? É o seguinte, nós temos um software que quando ele tem rigidez, ou seja, é difícil de mudar, né? Ou toda mudança simples acaba se tornando complexa e algo muito caro. Imobilidade, ou seja, os componentes ficam cada vez mais difíceis de serem reutilizados. Fragilidade, né? Você mexeu num negócio, num pedaço, quebrou outro pedaço, e o acoplamento excessivo, que é quando nós temos partes do software tão dependente de outras que invariavelmente, se você mexer numa ponta, acaba quebrando outra. Então, se você perceber, esses quatro pontos que eu tô trazendo aqui pra vocês, eles estão diretamente ligados, e eu tenho certeza que em algum momento aí da sua carreira, você já pegou softwares que são difíceis de ser reutilizados, né, que é difícil de mudar, qualquer coisa que você mexe, ele quebra, né, tudo tá grudado, é difícil conseguir fazer extensões, criar adaptadores para que você consiga ter mais opções de utilização ao longo do tempo.

**[03:11]** E a ideia do Solid foi exatamente essa, acabar com rigidez, imobilidade, fragilidade e acoplamento excessivo. E quando eu falo acoplamento excessivo, é porque nós desenvolvedores, a gente tem uma cabeça muito forte de falar, acoplamento é algo ruim no software. Na realidade, o acoplamento do software é algo necessário, porque as coisas precisam se ligar em algum momento. O problema é que quando você tem isso de forma excessiva, isso atrapalha para que o software, software consiga crescer e ser modificado ao longo do tempo. Então, por que o sólido é importante? Para evitar rigidez, imobilidade, fragilidade e acoplamento excessivo.

**[03:58]** Maravilha? Então, partindo desse princípio, como que veio esse nome sólID e quais são os principais, vamos dizer ali, princípios que a gente tem aí quando nós estamos falando de SOLID no dia a dia. Vamos falar sobre isso então. O negócio é o seguinte, o SOLID, no final das contas, ele é um acrônimo, ou seja, é a junção de alguns princípios e que acabou gerando essa palavra SOLID. E o interessante disso é que um cara chamado Michael Fedders, e você tem que conhecer, estude muito sobre esse cara, porque ele tem...

**[04:45]** Ele fez diversas contribuições ao longo dos tempos. Você consegue encontrar posts de fóruns dele até hoje. Então, assim, é muito interessante como diversas terminologias, né, que a gente acaba vendo no dia a dia, acabaram vindo através dele. Mas o ponto é que quando o Uncle Bob fez a publicação do livro e começou a trazer esses princípios, ele acabou percebendo que se você juntasse as letras iniciais numa determinada ordem, a gente tinha o nome Solid. E é por isso que o Solid chama Solid. O Solid chama Solid não por conta do Uncle Bob, mas sim por conta do Michael Fedders, tá? Então isso aí é um ponto importante.

**[05:32]** E o Solid, ele é a junção ali de cinco princípios principais. O S, que é o Single Responsibility Principle, que é o princípio da responsabilidade única. O O, que é o Open Closed Principle, que é o princípio aberto, fechado. O L, que é o Liskov Substitution Principle, o princípio de substituição de Liskov. O I, que é o Interface Segregation Principle, que é o princípio da segregação de interface. E o D, Dependency Inversion Principle, que é o princípio da inversão de dependência. E são exatamente esses princípios aqui que você vai aprender durante esse curso. Como eu disse para você, o nosso principal objetivo aqui é conseguir explorar cada letrinha dessa, trazendo, inclusive, as suas nuances.

**[06:25]** Existem alguns princípios que eles são mais escancarados, e você consegue perceber claramente quando algo não está sendo feito daquela forma. Mas existem alguns princípios que têm tanta nuance que a gente pensa que a gente sabe, mas, no final das contas, a gente está fazendo, entre aspas, tudo errado. Eu não gosto de falar tudo errado, mas existem alguns princípios aí que a gente pensa que entendeu, mas não entendeu. E eu já vou dizer pra você, já vou soltar o spoiler, inclusive porque ele é o primeiro princípio que a gente vai estudar, que é o princípio do SRP, o Single Responsibility Principle. Eu acho que esse princípio é um dos princípios mais difíceis das pessoas conseguirem entender, porque todo mundo cai nas principais pegadinhas dele.

**[07:19]** Então, daqui para frente, a gente vai começar a navegar sobre esse princípio, o S do Single Responsibility, e eu espero que eu possa te surpreender com algumas nuances que a gente vai trazer durante todo esse curso. Fechou? Então vamos nessa, galera.

---

← [Origem do SOLID](../m02-fundamentos/f413-m02-a05-origem-do-solid.md) · [Entendendo de verdade o SRP](../m03-srp/f413-m03-a01-entendendo-de-verdade-o-srp.md) →
