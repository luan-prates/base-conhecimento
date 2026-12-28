---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 2
titulo: "Iniciando o agregado Genre"
duracao: "15:03"
status: transcrita
conteudo_id: 8219
video_id: "e639d17d-98a9-4ae4-b509-9e9d266f0fb3"
temas: []
---

# Iniciando o agregado Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Apresentação do capítulo](../m07-dominio-genre/f336-m07-a01-apresentacao-do-capitulo.md) · [Implementando o activate e o deactivate](../m07-dominio-genre/f336-m07-a03-implementando-o-activate-e-o-deactivate.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai dar início a nossa nova entidade de raízes de agregação, nosso novo agregado, Genra, ou gênero. Bom, vamos lá então. Com certeza, a gente vai começar pelo teste, seguindo como sempre. Teste dos unitários aqui, eu tenho o domênio, Entity, e aqui a gente tem a nossa categoria. Eu vou criar aqui o nosso Genra, ok? Ok, uma vez criado aqui, vamos criar o teste mesmo dele também. E também vamos criar a fixture aí, só para a gente não perder o costume.

**[00:48]** Vamos lá. Eu acho que ela vai ter bem pouquinha coisa. Genra, fixer. Na verdade Genra, teste, fixer, né? Genra, teste, fixer. Beleza. Vamos passar aqui, tirar esses caras daqui. Esse cara vai ser public, né? Public. Vamos trazê-lo aí da nossa BaseFixer também, como sempre. BaseFixer. Ok, que veio lá do nosso column, né? Beleza. E aqui, bom, aqui, por enquanto a gente não vai ter nada, né? Então vamos deixar isso.

**[01:34]** Vamos só criar a nossa public class Genra-FixerCollection. Que vai implementar a nossa ICollectionFixer do XUnit. E aí, aqui dentro, a gente passa a nossa fixture. E vamos lá, daí usa esse cara, usa o XUnit. E aqui a gente coloca a nossa collection definition. Que é nameof desse cara. Perfeito, então aí a nossa fixture está ok. Depois basta a gente criar o que for preciso aqui. Vamos lá para o nosso teste, Genra-Teste, né? Bom, internal class, public class.

**[02:25]** Ok, e aqui a gente coloca a collection. Collection. Que vai ser nameof da nossa fixture. Vamos só trazer o XUnit aqui. Perfeito, aqui então. Belezinha. Aqui, quando eu for rodar os testes, eu separei por projetos. Então eu consigo rodar somente o que é teste unitário. Por enquanto a gente vai trabalhar com teste unitário, vamos rodar somente teste unitário. Vou rodar aqui só para a gente ver que está tudo certinho. Vamos lá. A gente tem os use cases, a gente tem a nossa categoria, né? Bom, tudo belezinha, acho que está tudo perfeito rodando aí.

**[03:12]** E bom, então agora o nosso Genra-Teste, né? A primeira coisa que a gente vai verificar é verificar se a construção dele está ok, né? Se ele se constrói belezinha. Então vai ser um fact mesmo. Ele já estava colocando aqui. Vai ser um fact. E o display name a gente vai colocar já já. Vamos até colocar aqui, né? Public void instantiate, né? Instantiate. Para testar a instanciação mesmo. Vai ser name of instantiate. Name of instantiate. Ok.

**[03:58]** Aí eu vou pegar aqui a nossa categoria. Só para puxar aqui o nosso trait para ficar no mesmo padrão. Beleza. Vai a domínio, né? Só que vai ser Genra. E vai ser parte dos agregados. Ok. E aqui é para a gente instanciar, né? Ver se ele está instanciando ok. E aí para instanciar eu vou apenas instanciar normalmente aqui, né? var Genra igual a new Genra. E aí conforme a gente havia falado, né? A gente vai ter um nome para ele, né? Vamos pôr aqui o gênero aqui. Or. Ok. Aí também a gente vai receber...

**[04:43]** Esse cara não tem descrição, né? O que ele tem? O que a gente falou ali que ele teria? Teria um nome, né? A galera poderia ativar e desativar. E teria a data de criação. Mas aqui o que a gente vai ter controle vai ser apenas o nome. E aqui também eu posso passar se está ativo ou não. Se está ativo ou não. Bom. Mas na verdade nesse primeiro teste aqui. A gente vai deixar esse parâmetro como opcional. Se está ativo ou não. Então eu nem vou colocar ele. Vou somente criar um novo Genra, né? Or. E aí a gente vai fazer os Asserts aqui, né? Então eu preciso que o Genra.name. Should be. E aí tem que ser Or, né? Então vou dar até um var, né? Genra.name.

**[05:30]** Genra.name igual. Or, né? Para eu conseguir depois fazer o teste certinho. Or. Genra.name. Or. E aí eu espero que o Genra.name seja Or. Beleza? E aí eu espero que o Genra.name. Na verdade primeiro de tudo aqui, né? Eu espero, claro, que ele crie, né? Que ele instancie aí. E também eu espero que o Genra.name. Should not be new. Not be new. Bom. Claro, né? Se ele chegar até aqui ele não vai ser. Porque se ele der algum erro aqui. Ele vai soltar uma exception aí. Ok? Genra.name.

**[06:15]** Should be. Aí o nome do Genra, né? Genra.isactive. Should be true. Tem que ser true. E o nosso Genra.createdAt. Aí a gente vai até pegar um pouquinho ali. O que a gente fez na categoria, né? Na categoria como que eu testei? Eu verifiquei isso, né? Verifiquei se a data era maior ou se a data era menor, né? Maior ou igual. Ou menor ou igual. Eu fiz assim. E também eu acabei que eu adicionei um segundo nesse cara, né? Eu fiz isso aqui. Então a gente vai fazer algo bem parecido aqui também. Então vamos pegar esse carinha aqui.

**[07:01]** DateTimeNow, DateTimeBefore. Ok. Vou pegar aqui também de exemplo. Vou testar a data. Beleza. Vamos voltar aqui no Genra. Então, ok. Na questão da data, deixa eu só colocar esses carinhas aqui para eu já... Já colocar ali, né? Primeiro aqui a gente vai pegar, fazer isso aqui. DateBefore, igual a gente fez. DateTimeBefore e o DateTimeAfter. DateTimeAfter. E o DateTimeAfter. DateTimeAfter também. Esse cara aqui não precisa. E no DateTimeAfter a gente adiciona um segundo aqui só para a gente garantir, né?

**[07:47]** Ok, então. Então eu pego o DateTimeBefore e depois o DateTimeNow, né? Com um segundo a mais. E belezinha. E aqui eu preciso verificar primeiramente, né? Created yet. Should. Not be new. Na verdade a data não ficaria sendo new nunca, né? Eu já posso testar direto aqui o default. Should not be same date as the default date. Ok. Ou também se colocar somente default vai surtir o mesmo efeito. Beleza. E aqui vai ser exatamente igual. O created yet. Maior.

**[08:32]** E o created yet. Menor ou igual. Tem que ser true, né? Porque ele tem que ser maior ou igual. E menor ou igual. E inclusive eu vou adicionar um segundo aqui para dar uma diferença legal aí para a gente. Beleza. Então aqui eu já estou testando, né? Testando ser distancioso. Distanciou tudo bonitinho. Então aqui está legal até o meu teste. Vamos ver aí se ele... Se vai dar certo. Now is active. Enfim. Na verdade agora eu vou só criar esse cara aqui em cima também. Using... Como a gente está aqui dentro do namespace general, né? Esse general aqui a gente já sabe que não vai dar muito certo. Então eu vou fazer aqui o domain. Entity, né? Igual a... Cycle.codeflix.category.

**[09:25]** Category.domain.entity. E aí vai estar aqui dentro do entity o nosso general. Então, domain entity eu vou fazer isso aqui. New domain entity.general. Beleza? Bom, então aqui pelo menos o nosso primeiro teste aí, né? Da distanciação do general está belezinha. Está ok. É isso mesmo que a gente precisava. Então vamos lá criar o nosso general então, né? Eu vou vir aqui no nosso search. O nosso domain. Nosso domain a gente tem um entity aqui, né? E aí vamos adicionar o general nesse carinha. Nova class. General. Beleza. Vai ser public aqui, né? Public.

**[10:10]** Esse carinha aqui eu não preciso. Bom, então o que a gente fez ali? Que a gente já sabe, né? Que a gente vai ter um name, né? Então um próprio id. E vai ter um string. A gente vai ter um name. Beleza? E a price também o set. Aí, próprio id novamente, né? A gente também vai ter o isActive. Vai ser um booleano, né? IsActive. Ok? E a gente também vai ter o createdAt, né? Então, próprio id novamente. Vai ser um dateTime. DateTime. CreatedAt. Bom, perfeito. É isso aí que a gente vai ter. A gente precisa de um construtor. Então vamos lá.

**[10:55]** General. GenerateConstructor. E geramos aí o nosso construtor. Ok. É, só que tem algumas coisinhas aqui que a gente colocou que não precisava, né? Então aqui, na verdade, o nosso createdAt não precisa ficar aqui. E esse createdAt aqui vai ser, na verdade, dateTime.now. Ok? IsActive também. A gente, por enquanto, não precisa aqui. Já começa com o isActiveTrue. True. E o único parâmetro que, de fato, a gente pegou, que a gente vai colocar, é o name. Beleza? Então vamos lá. Vamos ver se o nosso teste agora vai rolar. DomainGeneral, né? Vamos abrir aqui. Instantiate. Vamos ver se o Instantiate está rolando.

**[11:42]** Opa! Generators of container definition for true. Ah, deixa eu... Choose e deixa eu trazer, né? O nosso frontAssertions. Vai escrever aqui. Should. Beleza! Agora sim vamos rodar esse cara. Perfeito, né? Nosso primeiro teste aí, né? Instanciar. Beleza. Está instanciando. É o que a gente precisava, né? Instanciando aí, ok. Ah, bom. Um segundo teste aí também, um segundo construtor, né? É a questão de a gente passar aqui também se está ativo ou não. Vai ser legal a gente fazer um segundo teste. Vai ser Instantiate.

**[12:30]** With isActive. E aí a gente vai passar aqui um boolean. IsActive. E aí esse cara vai ser um theory. Theory. Em vez de um... Em vez de um fact, né? E a gente vai passar aqui alguns inlines. Alguns não, né? Somente dois. Que um vai ser true. Quando eu passar true. E outro vai ser false. Quando eu passar false. Inline data. False. Ok? E a gente vai receber o isActive como true e como false. Ok? Está reclamando aqui, né? Porque não foi usado ainda. Mas então a gente vai passar aqui. Com a vírgula isActive. E aí a gente vai colocar esse isActive como sendo o que a gente espera que ele dê aqui, né?

**[13:19]** Should be isActive. Ok? Bom, aqui ele está dando erro, né? Falando... Poxa, mas ainda não tem... Não tem construtor que recebe dois parâmetros. Vamos ver aqui como o teste se comporta realmente, né? Não vai nem rodar. Porque não tem mesmo. Vai quebrar. Está perfeito, né? É o que a gente precisava. Então vamos voltar aqui no nosso general. E agora vamos criar aí esse construtor que vai aceitar um novo parâmetro. Boolean isActive igual true. Só para ser o valor de true, né? Então aqui isActive. Ok? Se a gente for rodar lá o nosso teste. Aqui, vamos rodar. Belezinha. Bom, distanciando aí pelo menos, né?

**[14:06]** Distanciando e já conseguindo aí distanciar ele. Rodar os testes. Passar um parâmetro ali se é booleano ou não. O name aqui também. Aí a gente vai colocar esse name, né? Já para fixer. Mas a gente faz isso aí na próxima aula. Por essa aula aqui, por enquanto, a gente apenas aí fez o início aí dos construtores. Beleza? E bom, seguimos aí o TDD. Fizemos os testes. Aqui já começou a criar forma a nossa entidade de raiz de agregação de gênero. Beleza? E aí na próxima aula a gente parte um pouquinho ali para utilizar a fixture, né? Passar o name para vir da fixture. E também a gente já parte para criar os métodos de edição, né? Tanto quando eu precisar alterar nome, como também quando eu precisar alterar se está ativo ou não.

**[14:51]** Quando eu precisar desabilitar, né? Created yet. Nunca vai ser alterado. Então está tranquilo. E bom, beleza. É isso aí. Espero que vocês tenham gostado. Muito obrigado por estar comigo nessa aula e até a próxima, hein? Abração.

---

← [Apresentação do capítulo](../m07-dominio-genre/f336-m07-a01-apresentacao-do-capitulo.md) · [Implementando o activate e o deactivate](../m07-dominio-genre/f336-m07-a03-implementando-o-activate-e-o-deactivate.md) →
