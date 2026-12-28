---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Fundamentos de design patterns"
aula: 7
titulo: "Padrões populares"
duracao: "06:00"
status: transcrita
conteudo_id: 15507
video_id: "984d0ee2-fecf-4c62-8ce1-abcf641ac9c2"
temas: []
---

# Padrões populares

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Fundamentos de design patterns](f414-m01-fundamentos-de-design-patterns.md)

← [Categorização dos Patterns](../m01-fundamentos-de-design-patterns/f414-m01-a06-categorizacao-dos-patterns.md) · [Quando utilizar design patterns](../m01-fundamentos-de-design-patterns/f414-m01-a08-quando-utilizar-design-patterns.md) →

## Transcrição

**[00:00]** Bom pessoal, eu falei pra vocês que nós temos categorias de padrões, mas existem alguns padrões que eles são bem populares eu queria dar uma pincelada nesses padrões aqui, obviamente conforme a gente for avançando no curso a gente vai ver código, a gente vai entender como é que funcionam essas ideias, mas eu acredito que alguns desses padrões pelo menos você já ouviu falar tá, então, isso aqui é uma listinha rápida de alguns padrões que são bem populares e provavelmente você já trabalhou ou já ouviu falar, e se você nunca ouviu falar acredite que você vai aprender esses caras aí nesse curso legal? um padrão bem popular, né, e às vezes ele é bem controverso, mas dá pra, vamos dizer assim, nivelar esse cara de uma forma um pouco mais flexível, tá?

**[00:53]** Que é o padrão singleton. Eu lembro que quando... Eu acho que mais de 10 anos atrás, provavelmente bem mais que 10 anos atrás, o singleton, ele foi um padrão que muitas vezes ele era amado no início, depois um padrão um pouco odiado, por conta de algumas peculiaridades, a gente vai falar sobre isso, e depois novamente é um padrão amplamente utilizado. Mas a ideia do singleton, que é um padrão criacional, ele nos ajuda a instanciar uma classe criada para que a gente consiga trabalhar com recursos compartilhados. Basicamente é, como que eu consigo criar um objeto onde toda vez que eu precisar criá-lo novamente, uma nova instância não vai ser criada. Ele vai aproveitar aquele mesmo objeto que foi criado antes, exatamente para evitar inconsistência no sistema.

**[01:44]** Imagina que você tem um sistema de cache. Esse sistema de cache, né, e os dados do cache, eles têm que estar armazenados no mesmo componente. Imagina que, numa parte do meu programa, eu crio uma instância de cache. Outra parte do meu programa, quando eu preciso de um cache, eu acabo criando outra instância, e aí, o que que acontece? Os dados não vão bater. Então, o singleton ajuda muito nisso em relação. Imagina toda vez que você quer criar uma conexão com um banco de dados, você cria um novo objeto, abre uma nova conexão. O singleton acaba nos ajudando com isso, mas ele é bem controverso, porque como ele tem um objetivo de criar um objeto, mantendo uma responsabilidade às vezes ele acaba também encapsulando o objeto que ele cria deixando isso mais inflexível e em tese se o objetivo dele é criar um objeto e também utilizar um outro objeto, em tese ele tem mais de uma razão para mudança então em tese ele poderia estar quebrando o sólido, mas dá para contornar isso mas saiba que, eventualmente, quando você ouvir falar de Singleton, você pode ver, talvez, algumas pessoas torcendo um pouco o nariz.

**[02:51]** Eu acho que hoje em dia você não vai mais ver tanto isso, mas eu participei de uma época que era uma discussão sem fim. Outros padrões populares. Builder também ajuda a construir objetos, mas você tem uma modularização e uma gama de opções muito legal para que você crie um objeto de uma única forma, mas objetos que tenham características diferentes nós temos também o factory method que também ajuda a gente a criar objetos mas esse padrão ele acaba sendo uma fábrica de um objeto que faz com que a gente não tenha que entender como um objeto é criado. Você apenas chama e esse objeto é criado também para você. A gente tem o padrão adapter. Esse é um dos padrões que eu utilizo demais porque ele nos ajuda a conseguir criar componentes que tenham interfaces diferentes, mas que podem ser utilizadas com um componente em comum.

**[03:51]** É mais ou menos como se fosse um adaptador mesmo. Então eu tenho uma tomada que é redondinha, uma tomada que é quadradinha, mas eu quero que essa tomada possa ser utilizada em qualquer outra parte da minha energia, da energia da minha casa. Então, como que eu consigo fazer? Eu tenho um adaptador que faz com que eu tenha componentes com interfaces diferentes poderem se conectar em uma mesma coisa. Então, esse padrão é extremamente forte, extremamente utilizado. O Observer também é um padrão muito utilizado, apesar de que hoje em dia eu acredito que ele é muito abstraído pelos frameworks, ou seja, quando alguma coisa acontece, esse padrão acaba notificando os componentes que têm interesse em entender a mudança desse estado. E o Strategy é um dos padrões comportamentais que eu acho que é aquele padrão que você tem que saber.

**[04:53]** Normalmente você quer deixar seu software modular, você imagina que você cria um sistema que pode suportar várias formas de pagamento, mas toda hora que você quer realizar uma operação, na hora que você informa a forma de pagamento, por exemplo, ele tem que trazer o objeto correto pra você. Mas pra fazer isso, ele tem que trabalhar de uma forma extremamente modular pra você não ter que ficar mudando arquivos cada vez que você adiciona, sei lá, uma nova forma de pagamento, uma nova opção. Esses padrões aqui pessoal, que eu trouxe aqui pra vocês são padrões assim, bem claros bem populares, acredito que muitos deles você já ouviu falar e agora eu quero que você faça o relacionamento de que esses padrões, que são bem populares eles são padrões que foram catalogados em 1994 pela Gang of Four então por isso que eu trouxe aqui somente pra você começar a ter essa familiarização ligar os pontos caso algum momento você já tenha utilizado esses padrões, saibam que eles são também da Gang of Four, beleza?

**[05:58]** então vamos nessa

---

← [Categorização dos Patterns](../m01-fundamentos-de-design-patterns/f414-m01-a06-categorizacao-dos-patterns.md) · [Quando utilizar design patterns](../m01-fundamentos-de-design-patterns/f414-m01-a08-quando-utilizar-design-patterns.md) →
