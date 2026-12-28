---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de video"
aula: 4
titulo: "Polimento dos testes e das configurações"
duracao: "23:27"
status: transcrita
conteudo_id: 12668
video_id: "03866613-6e04-49c9-ac0b-08326824d6c2"
temas: []
---

# Polimento dos testes e das configurações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de video](f334-m20-api-graphql-de-video.md)

← [Implementando a query de video](../m20-api-graphql-de-video/f334-m20-a03-implementando-a-query-de-video.md) · [Trabalhando com presenters e models específicas para a camada graphql](../m20-api-graphql-de-video/f334-m20-a05-trabalhando-com-presenters-e-models-especificas.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos bem-vindos a mais uma aula. E bom, dando continuidade aqui, a gente fez o TDD, fizemos a implementação, vimos que está tudo passando bonitinho, mas como eu falei para vocês, falta agora dar uma pulida nos testes para fazer as verificações dos relacionamentos. Então, o que a gente vai fazer aqui? Aqui em cima, vamos lá para o primeiro teste que a gente faz lá e depois a gente vem para cá. Deixa eu fechar ele aqui. Beleza. Então, aqui a gente está pegando a resposta da query e serializando nesse objeto aqui, deserializando nesse objeto output e aí usando ele para comparar. O objeto output já tem ele para comparar.

**[00:45]** O objeto output já tem quase tudo da resposta, menos os relacionamentos. Então é isso que a gente tem que focar agora na verificação. Então como que a gente pode fazer? A gente pode vir aqui, hasPathsVide é na verdade o getAllCategoriesOutput. E aí fazer isso para os outros também. CastMembers GetAllCastMembers E os gêneros Gêneros GetAllGender Beleza, e aí a gente pode comparar Exatamente da mesma forma aqui Então Assert True Vamos fazer pra um, pra outro e pra outro, então, actual cast members, actual cast members, expected cast members e expected cast members aqui result is always zero ah, mentira na verdade a gente tem que comparar com esses de cima, né? então eu tô comparando com as pessoas erradas, então com os cast members e com os cast members actual categories actual categories com as categorias e com as categorias e por fim os gêneros, gêneros com os gêneros aqui. vou na verdade já vou botar esse teste aqui igual e aí depois a gente porta pra

**[02:47]** pra debaixo que está incomodando só é essa descrição a gente vai mudar isso na verdade, entity list path ponto entity list aqui tá, na verdade é o seguinte, pessoal. Esse cara aqui, por que não funcionou? Ele é uma lista, e eu esqueci disso.

**[03:36]** Pequeno detalhe, assim. Então, os vídeos é uma lista, a gente tá em torno de dois vídeos. E a gente tem que verificar para cada um deles. Ou então tentar fazer uma captura geral. Então o que a gente tem que fazer? Ou seleciona do primeiro, ou então a gente pode até... Deixa eu ver se funciona assim. Vamos ver se o JSONPath aqui consegue capturar dessa forma e capturar a lista de output. Vamos ver... Tá, não consegue. Beleza. Então, o que a gente tem que fazer? A gente tem que pegar do primeiro e depois do segundo.

**[04:23]** Ou então, na verdade... Deixa eu ver qual é a melhor forma de fazer isso. e depois do segundo ou então, na verdade deixa eu ver qual é a melhor forma de fazer isso a gente pode capturar assim então actual cast members zero e o do primeiro aqui depois um o do primeiro aqui depois. É um um um. Só que aqui fica meio ruim, né? A gente tem que ver depois uma forma de melhorar isso aqui. Então, um, um, um e aqui é que é de glórias beleza é assim acho que fica meio ruim na verdade o que eu acho melhor que a gente pode fazer?

**[05:30]** Vamos copiar esse cara aqui, ó, essa record class e vamos trazer aqui pra baixo. Record output. E aí aqui a gente vai trazer set de category, na verdade é getAllCategories.out, output, e para o gênero, getAllGend, video output, beleza. Aí o que a gente vai fazer?

**[06:35]** A gente vai desfilializar nesse output aqui. Assim a gente não precisa fazer isso. A diferença é que aqui agora eles são entidades diferentes, então a gente vai ter que comparar usando de outra maneira. Então por exemplo, a gente pode assert j assert that actual videos ponto deixa eu ver se da pra fazer isso is equal using recursive field by field element comparator ignoring some fields Beleza, a gente vai fazer esse cara aqui Só que a gente precisa primeiro verificar individualmente cada um deles Então deixa eu só trazer o assert that aqui Pra não ficar com esse prefixo grande e tosco Então a gente vai verificar primeiro o zero Opa então a gente vai verificar primeiro o zero opa então using recursive compare has deixa eu ver lá no a gente tem algum teste de model aqui, agora eu não lembro se a gente tem teste de models temos um teste de models aqui a gente está usando as field of property

**[08:16]** não é isso que a gente quer eu quero comparar cadê, cadê using recursive comparison, beleza, e aí ele compare ignoring, ignoring CastMembers e gêneros. . Deixa eu ver aqui. IgnoringFields Beleza.

**[09:04]** Agora a gente tem que fazer a comparação cadê e aí a gente vai verificar o expected videos aqui, propriedades do dos dois então aqui é que o vídeo a certitude é que o vídeo ponto .get0 você até pode colocar aqui firstVideo e secondVideo e secondVideo Beleza.

**[10:30]** Depois a gente até pode extrair isso aqui para uma função de verificação. Acho que para esse cenário vai fazer mais sentido. Então, firstVideo.castMembers.size igual a gente está como castmembers aqui .size e firstvideo.castmembers contains all show de bola, é isso aqui que a gente vai fazer para todos os outros então vamos trazer aqui então primeiro agora é o categories comparando categories, categories, categories, e aqui é gêneros, comparando gêneros, gêneros e gêneros, e aí isso aqui a gente pode extrair na verdade para uma função compareVideoOutput só que aqui a gente tem as categorias que a gente espera. Então, Expected Categories, Expected Cast Members e Expected Genres. e expected genres por fim, a gente vai ter na verdade um vídeo

**[12:12]** expected video e a gente vai ter aqui o actual video pra comparar então isso aqui não precisa estar aqui e nem isso aqui. E esse aqui também, actual video, actual video, actual video, expected categories, expected expectedCategories expectedCastMembers e expectedGeneras beleza, vamos lá em cima agora ajustar a chamada pra esse cara aqui, categoriesCastMembers genres, get0 get0 e a mesma coisa para o index 1 aqui. E a gente remove isso aqui. Show de bola.

**[13:14]** Então vamos executar. Ficou um pouco complexozinho, mas pelo menos não fica tão verboso quanto estava para acontecer. Então, aqui a gente tem os Expectors, a gente tem os vídeos, o Actual Video, está vendo? Com tudo setado bonitinho. Beleza, vamos ver se ele passou aqui. Passou, então ele comparou cada field, ignorando os dois que não tem. Depois vai verificar esse caso aqui e o pastor titulo cast members contenho cast members ah eu acho que ele falhou porque realmente o output do cast members ele é completo ea gente colocou só duas coisinhas aqui Então, ó Vamos colocar tudo aqui Pra ter um teste melhor, né?

**[14:12]** Deixa Open write aqui esse cara Open write Esse aqui também, open write Então, ó, cast members A gente devolve id name type created edge updated edge da categoria id nome description dos gêneros, id, nome, active, categories, created edge, updated edge, deleted edge só deixa eu confirmar se é isso tudo mesmo que a gente está retornando aqui deixa eu ver, gênero beleza, gênero é tudo cast member, tudo categoria, name ah, não tem description aqui faltou o description aqui getAllPorId beleza, vamos aproveitar e adicionar aqui, description, description. Beleza, agora tem description também.

**[15:34]** Beleza, id name description, vamos lá, vamos mudar de novo os testes para ver. Então, agora está até um teste mais completo, está comparando que todas as propriedades estão vindo de cada um deles. Está um teste bem broad. Ali, opa, alguma comparação falhou. Falhou o da categoria. Vamos ver o porquê que falhou da categoria. categoria, vamos ver o porquê que falhou da categoria. Expected Categories e Actual Video Categories, o Created Edge, deixa eu pensar, ah tá, é porque não tem createdAt aqui, aqui a gente está devolvendo esses dois, mas não tem lá no GraphQL, então por agora nós vamos tirar, só para ficar realmente compliance, então beleza, agora vamos rodar de novo, compliance então beleza agora vamos rodar de novo só pra quando eu digo compliance não é pra bater o computador no GraphQL né e se eu for adicionar tudo agora vai ficar difícil então beleza passou então passou bonitinho né agora a gente vai ter que copiar isso aqui.

**[17:08]** E vamos levar lá pra baixo. Pra esse outro teste aqui. Apesar que nem precisa, né? O intuito desse teste é mais verificar os parâmetros, né? Então nem vamos fazer isso aqui. Vamos tirar esses caras aqui. Vamos tirar esses caras aqui também por exemplo aqui só o que é uma listagem pode definir um recorde claro aqui e utilizar ele aqui. Então, videooutput, porque o expected videos na verdade agora ele vai ser esse cara aqui.

**[18:15]** public record string id apenas. Então a gente vai esperar que... aqui ó... se carinhas aqui, new video output passando esse carinha aqui como com o id dele.

**[19:09]** Ah, deixa eu ver, mas toda vez que a gente instancia, a gente pega um cara novo, né? Então, deixa eu... Java 21 e System Design. Finalvar, Finalvar. J21 e System Design aqui. Beleza, então agora a gente tem os identificadores deles. E a gente vai usar pra comparar aqui, ops, expected videos ids, expected videos ids, e aqui vai ser video output. Opa, vídeo output não como é que eu chamei? ah, vídeo id output só pra não conflitar o mesmo nome beleza, capturar o input e o input que é o que a gente quer de fato verificar.

**[20:27]** Então vamos rodar aqui com o test, com debug, só quero ver se isso aqui vai desfilarizar certinho, porque como eu estou declarando aqui no método, pode ser que tenha alguma dificuldade, mas aparentemente deu certo. E beleza, show de bola. Então, passou. Esse record class poderia, inclusive, estar aqui dentro também, já que é onde a gente usa ele. Mas aí eu acho que fica... é um método muito grande para isso. Então, vamos deixar lá fora mesmo. Bom, é isso, gente. Espero que vocês tenham gostado. Vamos recapitular aqui, então, o que a gente fez. O objetivo inicial dessa aula era a gente fazer as verificações das associações aqui, dos CacheMembers, dos Categories e dos gêneros.

**[21:15]** Ao começar a implementar essas associações, a gente viu que não estava batendo algumas propriedades que o GraphQL exporta do que realmente estava sendo exportado ali no método do useCase, que inclusive, já que agora é o mesmo, a gente está trabalhando com a mesma entidade aqui, o typeGênero, faz sentido sim a gente, por exemplo, modificar lá no caso de uso, ou talvez não no caso de uso, né? Acho que a gente deveria criar uma model aqui embaixo. Eu vou fazer isso na próxima aula, né? Para representar esses caras e trabalhar com o presenter aqui, tá bom?

**[22:03]** Então na próxima aula a gente vai ver isso aí. Além disso, na próxima aula não, porque a gente vai ver isso aí é além disso na próxima não pedindo a transmutação então é vou ver como encaixa aqui certinho pra ficar coisa é mais além disso a gente também teve que mudar a forma de comparar que os vídeos né porque a gente ficou mais fácil criar um record class com todos os mapeamentos para a gente fazer essas verificações que daí a gente desterializa o que está voltando naquele record class e compara os campos individualmente e com isso a gente conseguiu garantir que estava tudo passando bonitinho e no teste de baixo aqui, como ele é um teste menor para só verificar os argumentos customizados, que está sendo de fato feito, fazendo o bind correto dos variáveis para os argumentos, a gente mudou para buscar só o ID, e como a gente fez a mudança para buscar só o ID, a gente criou um recordzinho novo aqui, local mesmo, para deserializar esse cara, e é até uma coisa que a gente aprendeu agora, né?

**[23:03]** Então a gente não tinha visto isso no curso antes, dá para definir record classes dentro de um método muito poderoso e a gente definiu esse cara para verificar que os agidos que estão sendo retornados de fato fazem um sentido e o importante desse método é isso aqui a comparação das propriedades. Então é isso espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Implementando a query de video](../m20-api-graphql-de-video/f334-m20-a03-implementando-a-query-de-video.md) · [Trabalhando com presenters e models específicas para a camada graphql](../m20-api-graphql-de-video/f334-m20-a05-trabalhando-com-presenters-e-models-especificas.md) →
