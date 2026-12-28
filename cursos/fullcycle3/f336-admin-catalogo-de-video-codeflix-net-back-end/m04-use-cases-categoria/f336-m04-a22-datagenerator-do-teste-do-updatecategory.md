---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 22
titulo: "DataGenerator do teste do UpdateCategory"
duracao: "09:29"
status: transcrita
conteudo_id: 7769
video_id: "9fe9388d-ab90-436b-8760-df0ab904c62c"
temas: []
---

# DataGenerator do teste do UpdateCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Implementação use case UpdateCategory](../m04-use-cases-categoria/f336-m04-a21-implementacao-use-case-updatecategory.md) · [Teste do exception de not found do UpdateCategory](../m04-use-cases-categoria/f336-m04-a23-teste-do-exception-de-not-found-do-updatecategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E, bom, nessa aula a gente vai fazer o nosso Data Generator do teste do nosso novo Use Case, do novo Use Case do Update Categorizer. A gente vai criar um Data Generator, porque a gente fez o teste de realmente fazer o update de uma categoria, deu certo, mas para a gente ter uma amostra um pouquinho maior, a gente criou um Data Generator para gerar uns 10 dados para teste, para ficar fazendo o update. Então, vamos dar uma olhada aqui no nosso teste, como que está, né? É o Update Categorizer. É esse carinha aqui que a gente fez, né? Então, a gente cria aqui um exemplo categórico, e também criamos aqui um input desse carinha, e então testamos, né, para ver se alterou de fato, e a gente verifica.

**[00:47]** Então, eu posso colocar para ele vir desse Data Generator, tanto o input quanto a categoria, aí vai ser legal, vai gerar uns 10 inputs diferentes, uns 10 categorias diferentes, e a gente vai ter uma variedade bem maior de cabos aí, para já pegar alguma eventual falha que a gente não tenha percebido, né, algum Corner Case aí. Beleza? Então, vamos criar aqui o Update Categorizer de teste Data Generator. Esse aqui eu chamo, Class. Data Generator. Ok, comeu grande, mas enfim, é só para ficar bem expressivo aí. Public. Deixa eu tirar esse carinha, deixa eu não ousar. Ah, e Ok.

**[01:33]** Então, o primeiro carinha que a gente vai ter, vai ser um método static, né? Public static. Esse carinha é um Enumerable. Enumerable. De Array de Objects. Object Array. Ok. Get Categories to Update. Vai ser isso mesmo. E aí, ele vai na verdade receber, né, quantas vezes ele vai rodar. Vamos colocar aqui 10, mas depois eu vou ter que passar o parâmetro de qualquer forma. E Ok. Ele está reclamando aqui, porque a gente ainda não fez o return, né?

**[02:19]** Mas tudo bem. Então, desses 10 aqui, cada vez que ele rodar. Vamos lá então. Per. I. Int. Índice igual a 0. Índice menor do que o nosso sign, quantas vezes vai rodar. E o índice mais mais. Mais mais, para a gente ir incrementando. Então, cada vez ele vai passar aqui. A gente vai precisar da Fixture novamente, né? Então, a gente vai criar aqui um Var. Fixture igual a New. Update Category Task Fixture. Então, a gente cria a nossa Fixture aqui.

**[03:05]** Ok. E para cada interação, eu vou retornar uma Category e um Input. Então, a minha exemplo Category. Var.Example.Category. Vai ser igual a nossa Fixture, né? Fixture.GetValue de Category. Na verdade, GetExampleCategory. Ok. Category eu já peguei uma. Agora o Input, a gente vai gerar, vai criar ele aqui mesmo. Vai ser exatamente como está aqui. Var.Input. E aí, a gente passa aqui pela Fixture. E aqui, a gente já não vai fazer assim não.

**[03:51]** A gente vai deixar realmente vir um randômico. Porque aí a gente vai ter uma variedade até maior de casos, né? A hora que é igual, a hora que for diferente. Então, Fixture.GetRandomValue. GetRandomValue. Ok. Então, o nosso Input, a gente também está gerando ele aqui. Esse cara aqui, a gente... Update Category Input. Eu acho que a gente não vai precisar. Ele já vai conseguir pegar direto. Ok. E aqui a gente vai ter uma CategoryExample. E um ExampleInput. Example. Input também. E aí, a gente dá um YieldReturn aqui. Return. Yield. Na verdade, é YieldReturn, né? YieldReturn.

**[04:41]** New. Object. E aqui a gente passa o que vai vir no nosso Array de Objects. O primeiro vai ser o nosso ExampleCategory. E o segundo vai ser o nosso ExampleInput. Ok. Então, a gente já vai retornar pelo tanto de vezes que foi passado para o parâmetro aqui. Um exemplo de categoria e de input. E ambos gerados random. Então vão ser dados diferentes para fazer esses updates. Vai ser bem legal. Bom, e voltamos aqui no nosso teste. Agora ele não vai ser um Fact mais, vai ser um Theory. Porque a gente vai fazer essa... geração de dados random. Usar essa série de dados para verificar se está tudo certo.

**[05:29]** Então aqui, a gente vai colocar, na verdade, um ClassMember. ClassData, na verdade. ClassData. Esse ClassData... Ah, perdão, um MemberData. MemberData. Esse MemberData, primeiro a gente vai passar o MemberName, que vai ser o NameOf. E a gente pega o nome lá que a gente colocou. Que vai ser esse cara. Ponto. Nosso GetCategoriesToUpdate. Ponto. GetCategoriesToUpdate.

**[06:15]** Beleza. Segundo lugar aqui a gente vai ter o Parameters. Parameters. Aqui a gente vai, vamos colocar 10 mesmo, vai gerar 10 carinhas randômicas aí. E por último aqui a gente tem o MemberType. MemberType vai ser o TypeOf. Exatamente isso aqui que o Intellistence já gerou. Ele está dando um erro aqui, só verificar o que é. Ele gerou duas vezes. Vou apagar aqui. Beleza. Então agora a gente está recebendo uma categoria e um input. Vamos só confirmar a ordem, a categoria e o input.

**[07:01]** Esse carinha aqui vai receber uma categoria. Na verdade vai ser o exemplo categória, vai vir por parâmetro. Esse carinha aqui a gente já pode eliminar ele porque vai estar vindo no parâmetro. E o nosso input a gente também já pode eliminar ele porque vai vir no parâmetro. Então vai vir esses dois caras. E aqui vai ser o UpdateCategoryInput. Vai vir, na verdade aqui a gente pode pôr o UseCase. UpdateCategoryInput. Vai vir o input aqui. Eu vou quebrar aqui só para ficar mais fácil a gente ver. Category, exemplo categória.

**[07:51]** UseCase, UpdateCategoryInput. E o restante do teste não muda nada. A gente já está usando o input, já está usando o category aqui. Por exemplo, o retorno do nosso get é o exemplo categória. O input é o que a gente está usando aqui. Então, perfeito. O restante do método não muda, o restante do teste. Vamos ver se agora vai passar. Vamos voltar nesse carinha. E vamos rodar esse carinha. O UpdateCategory. Agora ele vai rodar vários. Ele vai usar essa série de dados gerados economicamente para validar se está tudo funcionando certinho. Passou. Se a gente vem aqui, a gente vê que ele rodou as 10 vezes. Gerou 10 dados nessa série com creators e assets diferentes. A gente vê o description está diferente.

**[08:37]** O id. O status. Se é válido, se não é. Be true, be false, be true. Agora está bem legal. Está uma série de dados legais para a gente garantir que está ok. Não é só um teste que a gente está fazendo. A gente sempre que passar aqui vai gerar 10 séries de testes diferentes e cada vez diferentes. E aí é bem legal para a gente ir testando e ir garantindo melhor. Então, perfeito. Nessa aula é isso. Na próxima aula a gente vai fazer o teste daquela exception de not found que a gente tem que pegar aqui por fora. A exception de not found também. Então vai ser o que a gente vai fazer na próxima aula. Beleza? Bom, espero que você tenha gostado dessa aula, de a gente ter criado o nosso Data Generator para o teste do Update Category. Na próxima aula a gente ataca a questão de pegar a exception aqui por fora.

**[09:25]** Beleza? Abração e até lá. Abraço, hein?

---

← [Implementação use case UpdateCategory](../m04-use-cases-categoria/f336-m04-a21-implementacao-use-case-updatecategory.md) · [Teste do exception de not found do UpdateCategory](../m04-use-cases-categoria/f336-m04-a23-teste-do-exception-de-not-found-do-updatecategory.md) →
