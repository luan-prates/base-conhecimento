---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 2
titulo: "Introdução ao GraphQL"
duracao: "04:04"
status: transcrita
conteudo_id: 9882
video_id: "dfec712f-da07-476d-89c5-b03eaa4545dd"
temas: []
---

# Introdução ao GraphQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Código-fonte](../m04-graphql/f316-m04-a01-codigo-fonte.md) · [Gerando esqueleto do servidor GraphQL](../m04-graphql/f316-m04-a03-gerando-esqueleto-do-servidor-graphql.md) →

## Transcrição

**[00:00]** bom pessoal agora a gente vai falar sobre um assunto que na minha opinião ele é muito bacana a honestamente eu não vejo tanta utilização como eu acho que deveria ter hoje em dia no mercado isso facilita muito a vida dos front-enders tá e a gente vai falar sobre GraphQL. O que é o GraphQL no final das contas? É uma chamada RPC comum, Client Servidor, mas enviada dentro de um formato cujo um servidor consegue entender e trazer apenas os campos que você está chamando. Então isso aí é uma coisa absurdamente fantástica tá então imagina que você do lado do front-end ou qualquer coisa que vai chamar esse servidor você quer enviar uma chamada como se fosse para uma API mas eu falo só quero nome e. Então, ao invés de vir todas as informações, o GraphQL permite que a gente tenha mais granularidade nessas informações.

**[01:14]** Então, isso aí é muito bacana. Uma outra coisa muito interessante é o seguinte, o GraphQL, de diversas maneiras, aos poucos, muita gente está começando a utilizá-lo como back-end for front-end. Como assim, pessoal? Vamos imaginar que a gente está no YouTube, legal? E para eu carregar a página do YouTube, eu tenho que fazer várias chamadas REST. Por quê? do youtube eu tenho que fazer várias chamadas rest porque porque eu preciso pegar os dados que estão ali na lateral eu preciso pegar as novidades eu preciso pegar um menu de subscribers e tudo mais ao invés tá de pra mobile eu pegar informações reduzidas porque eu não preciso de todas as informações para desktop eu preciso de outras informações para a televisão não preciso de todas as informações para desktop eu preciso de outras informações para a televisão eu preciso de outras informações então ao invés de eu ter uma única api que traz tudo e muitas vezes tem dados que nem são utilizados o que acontece no final do dia pra gente você pode utilizar alguma tecnologia que pra mobile ele sempre retorne com essas informações, pra televisão com essas e pra desktop com essa.

**[02:32]** Legal? Isso é muito interessante, isso normalmente a gente chama de back-end for front-end. Então você produz, você cria vários back-ends específicos pros front-ends que você precisa. back-end específicos tá pros front-end que você precisa o grande ponto é que se você perceber o que eu falei agora há pouco sobre GraphQL ele faz se você perceber a mesma coisa né ou seja eu posso pra televisão fazer a chamada e eu quero que só venha tais campos eu quero pra mobile só vem até os campos eu quero para desktop só vem a tais campos tá eu não estou dizendo que o greco é vai resolver todos os problemas do mundo para beckham foi front-end mas sem dúvidas isso ajuda demais tá então o que a gente vai fazer aqui nesse capítulo nós vamos entender tá como que funciona essa pegada do greco que o el a gente vai brincar com o playground do greco que o el nós vamos desenvolver uma aplicação super pequena mas que vai usar banco de dados que a gente vai ter relacionamentos e mesmo assim a gente vai conseguir trazer diversas informações, escolhendo quais informações vão vir, por conta do GraphQL.

**[03:51]** Legal? Então se prepara, porque tem muita coisa bacana vindo aqui nesse nosso momento que a gente está do curso. Beleza? Então vamos nessa!

---

← [Código-fonte](../m04-graphql/f316-m04-a01-codigo-fonte.md) · [Gerando esqueleto do servidor GraphQL](../m04-graphql/f316-m04-a03-gerando-esqueleto-do-servidor-graphql.md) →
