---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 3
titulo: "Design incorreto das URL"
duracao: "05:00"
status: transcrita
conteudo_id: 14741
video_id: "2f167a0e-df2b-46d3-b2a8-d8e4e02c5a84"
temas: []
---

# Design incorreto das URL

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Brincando com a aplicacao REST freestyle](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a02-brincando-com-a-aplicacao-rest-freestyle.md) · [Uso anemico dos verbos HTTP](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a04-uso-anemico-dos-verbos-http.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui do nosso curso de REST, agora nós vamos pegar aquele exemplo freestyle da nossa API de e-commerce e começar a ver os problemas que vão acabar sendo as oportunidades para a gente poder fazer a mudança e ir para a glória do REST. Então, repetindo o que eu falei na última aula, não tem certo e errado. Você pode ter um design da API daquele jeito ali, está funcionando e etc. A questão é que, para manter essa API durante bons anos, você vai acabar tendo problemas por conta da falta de padronização e daqueles pilares do REST que são muito importantes. Então, vamos começar aqui pelas URLs. A gente já viu esse painel aqui. Então essa API tem o uso totalmente freestyle, ela não tem um padrão.

**[00:51]** Mas até que a gente faz algumas coisas do tipo admin barra customers, ou só barra customers e faz alguma coisa Pelo menos tem um prefixo Que se aproximaria um pouco Do recurso lá do REST Que a gente vai falar depois Mas aí toda operação que é feita Tem um nome ali Ah, Create Customer Aqui até que está um pouco Ajustado assim Tem um certo padrão aqui Da forma que está Sendo utilizado Não está dentro do REST assim, um pouco, tem um certo padrão aqui da forma que está sendo utilizado, não está dentro do REST mas as pessoas, estou falando assim de forma genérica as pessoas que idealizaram esse padrão aqui pelo menos estão trabalhando nesse padrão que é colocar essa operação parece mais um remote procedurical como o Rayfield estava insatisfeito lá, mas a gente vai acabar remote procedure call, como o Ray Fielding estava insatisfeito lá.

**[01:51]** Mas a gente vai acabar tendo oportunidades aqui que quando várias pessoas começam a mexer nessa API, às vezes você começa até a trabalhar no português, aí coloca um list, aí não coloca o plural no final, que é o que está se trabalhando aqui no momento. E esse design vai se degradando com o tempo. Às vezes eu tenho, por exemplo, um update customer, da forma que eu coloquei aqui, e como a gente não está seguindo esse padrão, o update customer pode fazer mais coisas do que for. Então, o design também da sua API acaba afetando o restante das suas regras de negócio muitas vezes esse design chega até lá no banco de dados, dependendo da forma que você está trabalhando, então isso aqui não é REST, ele está utilizando apenas alguns conceitos e é o que normalmente é feito ah, estou utilizando REST, estou colocando admin barra categories, eu estou utilizando o REST e estou colocando o admin barra categories.

**[02:45]** Não, isso aqui não é REST. Tá? Tem esse create category aqui que está desvirtuando totalmente a operação. A gente não tinha que ter isso aqui. Tá? Não tinha que ter, na verdade, nada desses caras. Isso aqui faz com que a gente não trabalhe com aquele pilar da interface uniforme, lembra? que o Roy Fielding falou sobre isso aqui também no cart, a gente vê o caso aqui, o cart justamente tem esse cenário porque, ah, eu posso criar um cart sem estar autenticado mas eu posso estar autenticado também. Ah, então eu já vou fazer aqui um edit o cart, mas na verdade o cart está sendo criado e o item está sendo adicionado lá.

**[03:33]** Então, acabou afetando um pouco a regra de negócio como é que ela deveria ser. A gente está fazendo duas coisas, isso que não está claro na operação que você está fazendo. deveria ser, a gente está fazendo duas coisas, isso que não está claro na operação que você está fazendo. Enfim, então esses URIs têm que ser melhorados e também quando eu acabo trabalhando com os URIs sem um padrão, o que acaba acontecendo? Vai afetar a relação com os verbos HTTPs, nós temos vários. Aqui nessa API só tem o POST e o GET. Então, a definição, inclusive na dissertação do Ray Fielding, a definição do que você vai expor, ela é crucial, tá?

**[04:19]** Ela é crucial. Ela muda totalmente a forma que você vai ver quais serviços essa API está expondo. Então, isso aqui que eu fiz foi bem próximo do que eu vejo normalmente em APIs que não se trabalham com REST. Inclusive, a questão é essa, a gente saber que isso aqui não é REST no final das contas. A gente está se espelhando Em alguns princípios Estou usando verbos Quando eu quero consultar Quando eu quero fazer uma operação Eu uso POST É só isso Então vamos continuar nossa saga É isso aí e até a próxima

---

← [Brincando com a aplicacao REST freestyle](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a02-brincando-com-a-aplicacao-rest-freestyle.md) · [Uso anemico dos verbos HTTP](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a04-uso-anemico-dos-verbos-http.md) →
