---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio - CastMembers"
aula: 2
titulo: "Iniciando o teste da entidade e raiz de agregação CastMember"
duracao: "14:50"
status: parcial
conteudo_id: 8848
video_id: "81492083-67a8-4f74-a01b-e168b2c9d14a"
temas: []
---

# Iniciando o teste da entidade e raiz de agregação CastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio - CastMembers](f336-m11-dominio-castmembers.md)

← [Introdução ao capítulo Entidade CastMember](../m11-dominio-castmembers/f336-m11-a01-introducao-ao-capitulo-entidade-castmember.md) · [Iniciando a implementação da entidade CastMember](../m11-dominio-castmembers/f336-m11-a03-iniciando-a-implementacao-da-entidade-castmember.md) →

## Transcrição

> A legenda da plataforma termina em 05:36 de 14:50. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. Nessa aula a gente vai dar start, é iniciar a nossa implementação do Cache Member. Na verdade, iniciar a implementação não, é iniciar pelo teste, mas de certa forma iniciar a implementação. Lembrando que a gente está usando TDD, então tudo a gente começa pelo teste. Beleza? Então vamos lá. Aqui a gente vai vir nos testes, né? Meus unit tests, venham aqui no meu domémio. Entity, eu já tenho o Category, eu já tenho o Genre. E vamos criar um novo carinha aqui que vai ser o Cache Member. Vamos lá. Cache Member. Ok. E aqui a gente vai, conforme a gente faz ali nos outros, né? A gente vai ter o nosso Cache Member Test, que vai ser o carinha que vai testar o nosso agregado.

**[00:47]** Cache Member Test. E também teremos o nosso Cache Member Test Fixture. Ok? Cache Member Test Fixture. Ok. Vamos começar aqui pelo Test Fixture, né? Vamos tirar esses carinhas aqui. E aqui poderia ser Public, mas vamos colocar Internal. Na verdade vamos colocar Public, né? A gente vem usando Public, mas poderia ser Internal também. A gente vai ter esse carinha e ele vai herdar lá do nosso Base Fixture. A gente tem um Base Fixture nesse projeto, né? Que é onde a gente já coloca o Faker ali, com bogos, né? Bastante coisa legal. E aqui a gente vai ter também um Public Class, que vai ser a nossa Collection da Fixture.

**[01:40]** Vamos aqui. A gente tem o Cache Member Test Fixture. Test Fixture. Collection. E esse cara vai herdar no nosso E-Collection Test Fixture. E-Collection Test Fixture. Ok. Que por genérico aqui a gente vai receber o nosso... O nosso carinha de baixo aqui, né? O Cache Member Test Fixture. Ok. Vamos lá então. Esse carinha aqui é do XUnit. Opa, se vi algo errado. E-Collection Test Fixture. É a verdade. E-Collection Fixture. E-Collection Fixture, né? Não tem o Test aqui. Mas perfeito. E aqui eu só vou dar uma marcação pra ele aqui, que é uma definição de Collection, né?

**[02:28]** Então Collection Definition. Ok. Name of. Da nossa Fixture. E até então, belezinha. Belezinha aqui a parte do nosso Test Fixture, né? Pelo menos até então. Vamos aqui pro Cache Member Test, de fato. A gente tá usando como Public também a classe do teste. Então vamos colocar Public aqui. Tirar esse cara. Na verdade a classe do teste tem que ser Public, né? No XUnit. E aqui nesse cara a gente vai falar que ele vai receber a Collection, né? Opa. Na verdade. Collection. Que vai ser. Name of. Da nossa Fixture. Que a gente acabou de fazer, né? E aqui eu tenho que trazer do XUnit também. Belezinha. Ok.

**[03:13]** Public. Perdão, né? Public Class Cache Member. Nesse cara a gente já sabe que a gente vai receber então a nossa Collection, né? Private Cache Member Test Fixture. Na verdade a Fixture, né? Que a gente vai receber. Que vai ser. Fixture aqui mesmo. E a gente precisa injetar no Construtor, né? A hora que eu receber no Construtor eu salvo ela aqui. Então vamos lá. Override. Ok. Belezinha. E ok. Vamos fazer assim só pra ficar um pouco mais fácil de ver. Belezinha então. A gente recebe o injetado aqui e coloca. Até aí tudo certo. Recebe o Cache Member e coloca aqui. Sem erro, né? Então vamos para o primeiro teste. Aqui. A gente coloca um Fact, né? O primeiro teste vai ser o Instantiate. Então display name vai ser igual.

**[04:00]** Name of. Instantiate. Que a gente vai criar agora, né? Vamos lá. Esse é um public void mesmo. Instantiate. Por enquanto ele não tem nada. Ok. E aqui no Trade. Trade. Vai ser algo do Domain então. Domain. E aqui a gente coloca o nosso. Cache Member, né? Aggregates. Que são os agregados. Os testes dos agregados. Então. Testes dos agregados. Cache Member. Que vai estar aqui no Trade Domain. Vamos só ver se foi assim mesmo que eu coloquei no outro. Aqui só pra confirmar. Domain.

**[04:46]** Category. Aggregates. Isso mesmo. Perfeito. Certo. Então ok. Aqui a gente já tem o nosso display name. E o nosso Trade. E o teste configurado, né? Bom. De base era isso que a gente precisava. Então agora bora. Bora realmente fazer o teste aí. Agora é só colar um pouquinho. Colar na verdade na lógica. Bom. Pensando no que a gente falou do Cache Member. O Cache Member ele vai ter um nome, né? E vai ter um tipo, né? Ele pode ser Director. Ou ele pode ser Actor, né? Pode ser Ator. Pode ser Diretor. Por enquanto a gente vai trabalhar só com esses dois tipos. Ator ou Diretor. Ok? E que são os principais também, né? Todo site de filme que a gente vê. Catálogo de filme que a gente vê. Atores, né? Atores e Diretores, né? Mas ok. Então. A gente vai trabalhar com esses dois tipos. E lembrando que a gente também tem o ID, né? Tem o Created Ads. E na verdade é isso. É o ID. Created Ads. Nome e tipo, né? Então vamos lá. Esse teste aqui vai ser se eu consigo instanciar. Se ele está instanciando ok.

**[05:31]** Só para a gente iniciar aí. Para a gente ir lá e realmente criar a instância desse cara, né? Criar na verdade a implementação desse carinha. Então vamos lá. Vamos lá.

---

← [Introdução ao capítulo Entidade CastMember](../m11-dominio-castmembers/f336-m11-a01-introducao-ao-capitulo-entidade-castmember.md) · [Iniciando a implementação da entidade CastMember](../m11-dominio-castmembers/f336-m11-a03-iniciando-a-implementacao-da-entidade-castmember.md) →
