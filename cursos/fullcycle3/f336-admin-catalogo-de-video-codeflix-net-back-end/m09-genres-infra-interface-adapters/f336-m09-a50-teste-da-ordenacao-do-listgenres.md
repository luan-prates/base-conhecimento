---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 50
titulo: "Teste da ordenação do ListGenres"
duracao: "11:28"
status: transcrita
conteudo_id: 8674
video_id: "080ba55e-caad-415c-8465-0c210aae9d87"
temas: []
---

# Teste da ordenação do ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado da busca textual do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a49-teste-integrado-da-busca-textual-do-listgenres.md) · [Recapitulando](../m09-genres-infra-interface-adapters/f336-m09-a51-recapitulando.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai dar prosseguimento, né? Chegamos aí ao nosso último teste dos X-Gemeras, que vai ser o teste da ordenação, ok? E aí, novamente, a gente vai pegar uma boa base aqui no nosso Gemera Repositório de Teste, né? O da ordenação é este último aqui. A gente vai pegar alguns inline-datas, né? Ele vai receber o ORDER BY e o ORDER. E a gente vai fazer o teste. E nesse cara tem aquele ponto, que é o CLONE GEMERALIST ORDER, né? Onde eu faço um clone ordenando ali. O que a gente já tem aqui, a gente vai clonar pra lá também, né? A gente vai copiar aqui da fixer pra nossa classe, beleza? Mas vamos por partes, então. Primeiramente, eu vou pegar este cara e os parâmetros aqui, ok?

**[00:49]** Então, vamos voltar lá no nosso ListGemerasTest, belezinha? A gente já tem o SEARCH BY TEXT aqui. A gente vai copiar, na verdade, este carinha de cima. Eu vou dar um CTRL-C, CTRL-V nele aqui. Porque ele já gera uma lista de gêneros de exemplo de maneira diferente, né? Sem ter os nomes específicos aqui, a gente vai preferir assim, nesse teste. Ok. Belezinha? Só tinha essa, né? E aqui a gente põe ORDERED. ORDERED. E aqui também, ORDERED. Belezinha? Vamos pegar os parâmetros aqui. Os parâmetros são estes caras aqui. Belezinha? E aqui também a gente vai acabar mudando este cara.

**[01:39]** Opa! Certei errado aqui. Este cara aqui, né? Opa! Não, esse não. Na verdade, este aqui. Beleza. Vai ser ORDER BY e ORDER, né? Ok. Estes carinhas aqui vão ficar no INPUT. Eu vou vir aqui no meu INPUT. E agora este PAGE e PER PAGE aqui, a gente pode deixar um padrão, né? De 1 e 20. Ok? Só para trazer tudo. Aqui a busca textual não vai ter. O SEARCH, na verdade, vai ser este carinha aqui, né? ORDER. E o ORDER BY, na verdade, o SEARCH vai ser... Deixa eu só ver aqui. Falta o SEARCH mesmo.

**[02:26]** O SEARCH, né? É o item... Ah! E a DIRECTION aqui que vai ser o... Na verdade, o ORDER mesmo. Este ORDER aqui, né? ASCENDENT e DESCENDENT. Então, eu vou fazer isto aqui. Antes do nosso INPUT, aqui eu vou dar um VAR, né? ORDER... Opa! ORDER ENUM vai ser igual a este cara aqui. Igual a ESC, né? Que é o que eu passei aqui. Se for ASCENDENT, então vai ser o ENUM... Opa! Vai ser o ENUM, que é o SEARCHORDER. Deixa eu só ver se é SEARCHORDER mesmo.

**[03:11]** Isso, SEARCHORDER. Aí eu dou um ponto aqui. E se for igual ao ASCENDENT, vai ser o ASCENDENT, né? Se for o contrário, vai ser o DESCENDENT. DESCENDENT... DECRESCENT, na verdade, né? E aí, o ORDER ENUM é o que eu vou passar aqui. Só ver qual vai ser. Vai ser o GEAR, né? Então, eu vou dar um GEAR. Dois pontos. Três pontos. Esse cara aí. Ok. 1, 20, a DIRECTION vai ser o ORDER ENUM. Enquanto aqui também o nosso ORDER. O ORDER BY, que é o parâmetro. O ORDER BY vai ser o ORDER.

**[03:59]** The best overloaded list in our input does not have a parameter ORDER BY. Ah, é ORDER mesmo? Bom, vamos só confirmar aqui. É o SEARCH, na verdade. SEARCH. Beleza. SEARCH vai ser o ORDER, né? Que é qual item que ele vai ordenar. E o DIRECTION aqui vai ser o ASCENDENT ou o DECRESCENT, né? Crescente ou decrescente aí. Que é o ORDER ENUM. Belezinha. Bom, aqui eu não precisava nem ter quebrado esses caras. Posso colocar tudo aqui na mesma. Beleza. Posso colocar aqui também. Belezinha até aqui. Ah, ok. Então o INPUT está ok. Eu vou dar um HANDLE aqui. E aí a gente precisa testar algumas coisinhas, né? Nosso ORDER BY não foi utilizado.

**[04:47]** Não foi o ORDER BY que eu coloquei aqui. Foi o ORDER, né? O ORDER BY, na verdade, o ORDER é esse aqui. Ah, ok. Certo, então. Aqui eu vou gerar os itens. Vou gerar dez itens mesmo. Dez itens. Vou gerar as categorias. Vou colocar aqui o relacionamento. Belezinha. Inserir. Ok. Aí o INPUT eu coloco esses itens. E rodo ele. Beleza. Aqui o ITEMS SHOULD HAVE COUNTS. Vai acabar trazendo todos, né? Então eu vou pegar... Eu vou pegar os itens, né? Vai acabar trazendo todos, né? Então eu vou pegar o EXEMPLO-GEMAS.COUNT mesmo. SHOULD HAVE COUNTS. EXEMPLO-GEMAS.COUNT. TOTAL também pode ser EXEMPLO-GEMAS.COUNT.

**[05:33]** Ok. E para cada um que ele passar, né? Ele vai executar esses testes. Bom, aqui vai dar erro. Mas vamos rodar só para a gente ver se realmente está dando erro. Conforme a gente espera. Por quê? Porque eu não ordenei. Ah, na verdade talvez venha de erro, né? Apesar de eu não ter ordenado, eu também não cobrei a ordenação aqui. Bom, beleza. Pelo menos eu sei que ele está trazendo este item. Mas na verdade ele está errado porque eu não ordenei. Então eu estou dando FIND em qualquer item aqui, né? Para ordenar eu vou acabar fazendo igual eu fiz aqui no nosso teste ali do repositório. Primeiramente eu vou precisar clonar, né? Fazer esse cara. Gerar um clone. E depois eu vou fazer assim. For índice igual a zero. E aí eu vou ter que pegar o índice de cada um e ver se eles batem. Então primeiramente vamos fazer isso aqui.

**[06:19]** Vou clonar. Clonar ordenado. Vamos lá. ListGenerateTest. Então antes de eu começar os testes aqui. Antes de eu começar a passar. Eu vou fazer a clonagem ordenada aqui. CloneGenerate. Acho que eu não copiei a clonagem, né? Vamos voltar lá. E vamos pegar essa clonagem aqui. Que é um pouquinho complicadinha, mas a gente já fez aqui. Então vamos só reaproveitá-la lá no nosso cara. Aqui no ListGenerateTest a gente vai lá na nossa fixture. E vamos aqui. E vamos ainda na fixture de cima, que é a GenerateBaseFixture aqui. Apesar de que essa ordenação é algo bem específico, né? Desse carinha específico.

**[07:04]** É bem específico da listagem ali. Desse search, né? Então não precisa colocar na nossa abstração não. Vai ficar aqui realmente. Generate. Eu vou precisar, na verdade, dar um Domain Entity aqui. Vamos lá. Domain Entity. Vai ser igual catálogo. E aí é que eu pego o Domain. Domain.Entity. Domain Entity. Beleza. Domain.Entity.Gemera. Beleza. Clone.Gemera.ListOrder. Vish. Domain.Entity.Gemera. Vou pegar o de estágio, né? OrderBy e SearchOrder.

**[07:50]** Esse SearchOrder pode vir do nosso enum. Beleza. Aqui também. Fazer a mesma coisa. Gemera. Beleza. Ele vai ordenar. Esse OrderBy aqui eu acho que coloca no link, né? Ok. Agora com o link então é isso de atrás. Em tese tá ok. Vamos voltar aqui no nosso ListGemerasTest. Ok. Lá embaixo a gente vai ter o nosso último carinha, que é esse cara. Beleza. Passei aqui pra ordenar. Ele tá no mesmo nesse cara por quê? TheName.Example. Ah, não existe, né? Tem que pegar esse cara aqui. ExempleGemeras. Beleza. ExempleGemeras. O OrderBy existe. E o SearchOrder aqui eu acho que eu chamei ele só de OrderEnum. Então aqui. OrderEnum.

**[08:35]** Beleza. São esses caras que eu tenho que passar pra fazer esse clone. Então beleza. Aquele clonou. Bonitinho. E o que eu vou fazer? Vou fazer exatamente igual também o que a gente fez lá. Eu vou fazer um ForEach. Do index. E buscar os nossos linkings ali. Vamos voltar aqui. Na verdade é voltar aqui, né? Então na hora de testar, em vez de eu fazer esse ToLink e ForEach, eu vou fazer isso aqui. Ok. Opa. Ok. Então aqui eu vou pegar o ExpectedItem, que vai vir aqui no nosso ExpectedOrderAtLeast. Ok. E o OutputItem. Eu acredito que aqui vai até bater. Aqui.

**[09:20]** Ok. O OutputItem é o que vem no OutputItem de fato. Só vou pegar esses caras aqui. Tirar esse carinha daqui. E aí o ExemploItem não tem mais nada. Na verdade o ExpectedItem. ExpectedItem. E ExpectedItem. Ok. E o OutputItem, né? Existe. É o que a gente trouxe ali também. E ele tem que bater. Vamos ver então se isso aqui está funcionando. Se isso aqui vai passar certinho. Ok. E eu gerei ali, né? Gerei os exemplos. Gerei algumas categorias de exemplos. Solicitei a ordenação aqui, né? Dei o handle no useCase. Então depois, para testar, eu gerei uma lista ordenada no nosso próprio teste. Ordenada pelo próprio fixer. Para a gente ver ordenado em memory aqui. Para a gente ver se bate com a ordenação ali do nosso...

**[10:08]** A ordenação que o nosso índice de framework vai fazer ali. Juntar o banco de memória. Então aí por isso que eu uso o índice para o índice bater certinho. Porque a gente não quer que o índice se bata errado. A gente quer que o índice se bata certo. Então olha. Então aí por isso que eu uso o índice para o índice bater certinho. Porque agora a ordem conta, né? Para o nosso teste passar. E a gente vê se bate. Vamos lá. Vamos olhar esse cara. Esse carinha aqui é o rgrad run. Vamos ver. Ok. E passou. Bonitinho. Realmente ele conseguiu ordenar certinho. De acordo com a ordenação que a gente fez ali, né? Por código, né? Que a gente fez ali por link no próprio... No próprio afcorememory lá. E deu certinho.

**[10:53]** Bateu. Bateu os índices. Então perfeito. Era isso. E esse aqui é o nosso último caso aí de teste, né? Do nosso último use case referente a gemra também. Que é a listagem, né? A busca aí pelo nosso gemra. Beleza? E bom. Nas próximas aulas então a gente parte aí para as próximas etapas, né? Que vai ser o... O nosso... A nossa criação aí da API. Da parte de gemra da API, né? Os controllers. O test-end-to-end. Vai ser bem massa. Beleza? Bom, muito obrigado por estar comigo em mais uma aula. E até a próxima, hein? Valeu. Abração.

---

← [Teste integrado da busca textual do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a49-teste-integrado-da-busca-textual-do-listgenres.md) · [Recapitulando](../m09-genres-infra-interface-adapters/f336-m09-a51-recapitulando.md) →
