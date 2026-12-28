---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 14
titulo: "Implementando a validação do relacionamento com as categorias"
duracao: "18:38"
status: parcial
conteudo_id: 9832
video_id: "c4f0e207-aa08-437d-bf12-54a257a41929"
temas: []
---

# Implementando a validação do relacionamento com as categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste em da validação se as categorias existem](../m16-videos-use-cases/f336-m16-a13-teste-em-da-validacao-se-as-categorias-existem.md) · [Teste do relacionamento com genres no use case CreateVideo](../m16-videos-use-cases/f336-m16-a15-teste-do-relacionamento-com-genres-no-use-case.md) →

## Transcrição

> A legenda da plataforma termina em 14:10 de 18:38. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na aula a gente vai de fato implementar ali, né? A gente fez a visualização dos IDs das categorias, o nosso teste, e agora bora lá implementar esse cara. Então, eu vou pegar aqui, né? O CreateVideo, CreateVideo, ok. A gente não recebe ainda, né? O repositório de categorias. Vamos colocar ele aqui. Vai ser o CategoryRepository. Vamos lá. CategoryRepository, belezinha. Então, agora também a gente vai... Opa! Na verdade tem um pouco de categoria aqui também. CategoryRepository, ok. Deixa eu trazer aqui. É, acho que já veio. Vou colocar aqui também que eu vou inserir. Nosso construtor.

**[00:48]** E ele vai ser o CategoryRepository. Repository. CategoryRepository, beleza. E eu coloco ele aqui. Então, CategoryRepository é igual a CategoryRepository, belezinha. Quebrar aqui também um pouco. Beleza. Bom, ok. Perfeito, já criei aqui. Então, aqui agora eu vou fazer a validação. Então, eu vou vir aqui. E claro, a validação eu vou precisar dela somente... Opa! Na verdade é aqui. Eu vou precisar da validação somente nos casos em que de fato existe esse cara. Então, de fato tenha categorias, tenha passado categorias ali. Então, eu vou colocar aqui a validação.

**[01:38]** E essa validação vai ser o seguinte. Eu vou pegar o meu CategoryRepository e aí eu tenho o método getIdsListByIds. Até aqui tudo bem. Vou colocar aqui var persistenceIds igual. Tem que dar always. Vou pegar o repositor, getIdsListByIds. A gente vê aqui, a gente vai receber os ids. E também é um cancellation token. E a gente já tem um cancellation token aqui em cima. Cadê? Aqui. Eu vou passar ele. O outro carinha são os ids. Vou quebrar aqui pra ficar legal. Esses ids, na verdade, eu vou quebrar só um. Esses ids aqui vão vir no input, então vai ser input com categoriaids. E a gente já confirmou que tem, existe, de fato, categoriasids aqui em cima, porque a gente fez o if aqui. Então, ele vai chegar aqui tendo categoriasids. E para que eu mando aqui, isNotNameHere, ok. CannotConvertSystemIrRegionAlwaysSystemTo GenericList. Ok. Então, a gente dá um tourist nesse caso.

**[02:44]** Não tem importância. Vem aqui e tourist. Beleza. Então, agora ele vai ser uma lista. Ok. O cancellation token. Então, pronto. Aqui vai pegar, vai mandar para o banco e vai retornar os ids que estão na persistência. Feito isso, o que a gente vai fazer aqui? A gente vai comparar os ids que estão na persistência e os ids que a gente mandou e ver se estão batendo. A gente consegue comparar facilmente, verificar se o número de ids que veio da persistência não é menor. Se for menor, é porque está faltando algum. E é isso que a gente precisa verificar. Então, persistencyids.count Se for menor que o nosso inputcategories.count aí algo está errado.

**[03:32]** count. Aqui não precisa, né? Aqui eu preciso também, né? Chamar o método. Aqui ele já conseguiria. Acho que aqui deixa eu só confirmar se é um int. Ok. E aqui também é um int. Então, beleza. Não precisa chamar o método, né? Então, beleza. Se os ids que vieram forem menor do que os ids que estavam, aí é um problema. E a gente vai ter que verificar aqui quais os ids que não estão, que estão em um e não estão no outro, e dar aquele exception. Então, eu vou primeiro pegar aqui a var notFoundIds que vai ser igual. Eu pego o carinha que tem todos os ids, que é esse cara, né? Nosso input. Dou um findAll. E nesse findAll, eu acho que vou precisar dar um toList nele. Vamos ver se ele vai achar o findAll. Não. Vamos dar o toList, então.

**[04:24]** toList. Ok. Eu dou o findAll e eu passo aquele filtro. E o filtro é, eu quero somente o que ele não encontrou, que é o que não está aqui no PersistenceIds. Então, eu venho aqui. PersistenceIds. Contém aquele cara, né? E o que não, na verdade, o que não contém, o que não está nele, né? Poderia renomear esse cara pra pegar o id, pra ficar mais legal? Poderia. Então, vamos lá. Ok. Um toList e eu dou um findAll. E eu vou procurar todos os ids que vieram que não estão contidos no PersistenceIds. Ou seja, o que não está contido na minha Persistence é o que veio errado. Não tem motivo pra aquele cara ter vindo porque ele nem existe no meu sistema. Então, é esse o cara que eu vou dar o exception. Então, eu venho aqui e crio um exception.

**[05:24]** Show. Opa. Show new. Aí a gente tem aquela questão do related. Related. Opa. Related. Aggregate. Related. Aggregate. Related exception. Esse cara não está aparecendo aqui. Lá no nosso teste ele apareceu tão rápido. Vamos pegar aquele teste mesmo. Related. Aggregate exception. Show new. Related. Aggregate exception. Vamos ver se a gente tem que importar esse cara. Ele já está aqui. Então, vamos lá. Bom, vou precisar só da mensagem, que vai ser aquela mensagem que a gente colocou lá no nosso teste. Vamos pegar ela. Deixa eu ver. Foi esse cara aqui.

**[06:12]** A gente copia até o SnapFound, que ele vai ser o útil. Por quê? Porque aqui a gente vai passar os IDs. E os IDs são os caras que a gente SnapFound. E a gente dá um ponto join. E aí une eles com com vírgula. Será que é string aqui? Acho que é string mesmo. Boa. Acho que não. No verbo de formato join that takes one argument. Não pega um argumento.

**[07:00]** Acho que vai ter que ser string join. String. Join. E aí vem o caractere separador, que é a vírgula. E o SnapFound. Aqui eu posso quebrar esse cara. Perfeito. Se ele ver que existe algum ID que não estava na nossa persistência, ele solta um exception, que é o relatedAggregateException, relatedCategory IDs, SnapFound. E é isso. Vamos ver se esse carinha vai rodar. Vamos pegar aqui o nosso teste. A gente tem dois testes aqui para rodar. Vamos rodá-los.

**[07:52]** Muito provavelmente vai quebrar alguns testes, porque a gente alterou o construtor. Então, um teste agora vai passar, mas outros vão quebrar. Vamos voltar lá. Esse aqui é um dos que vão quebrar. Por que? A gente não passou o mock. Aqui eu posso, só que esse cara vai retornar um NULL quando ele for chamar. Mas, apesar disso, eu não estou passando nem a categoria. Então, eu posso só mandar. Vem aqui. mock.off Esse mock vai ser um mock do eCategoryRepository Ok.

**[08:40]** Posso fazer exatamente o mesmo com esse cara. Esse cara foi no createVideo. Eu ainda não passei a ID, então ele nem vai usar. Esse outro cara foi no createVideo. Então, esse cara eu vou passar de fato. E aí, esse cara aqui vai quebrar, muito provavelmente. E o outro é o nosso carinha. Ah, também tem esse aqui. Ok. E perfeito. Vamos rodar todos esses testes e ver quais vão quebrar. Por que é muito provável. Alguns vão quebrar, porque agora o que a gente estava testando os ID, ele vai passar ali na o nosso category na nossa validação de categorias. E aí, a hora que ele passar lá, que é esse aqui.

**[09:28]** O nosso whenCategoryIsInvalid, ele até quebrou certinho. Realmente deu o accesso, o reesperado, tudo belezinha. Mas esse teste de cima, que é o que eu passo as categorias, ele deu erro também. Você vai ver aqui. Foi porque ele recebeu um exception noReferenceException. Enfim, ele esperava que tivesse algo. Por que esse noReferenceException? Foi o retorno desse cara aqui. Do notFound. Na verdade, foi o retorno desse cara aqui. Retorno nulo pra cá. E aí, ele acabou vindo aqui no count. Era nulo, quebrou. Que não era pra quebrar, era pra retornar que seria uma lista vazia. Mas por que? Porque a gente não colocou nenhum retorno aqui. Então, vamos ter que acabar colocando um retorno. E nesse caso, o retorno vai ser exatamente a lista que a gente realmente está passando. Então, vou voltar aqui.

**[10:16]** Vou precisar também do... Na verdade, aqui já não vai ser esse cara, né? A gente vai precisar, de fato, do mock. Então, vou vindo aqui. RepositoryMock vai virar VideoRepositoryMock. Ok. E esse RepositoryMock aqui vai virar CategoryRepositoryMock. E ele vai ser o que? Category Repository Mock. Algo tá errado. Ah, na verdade, né? CategoryRepositoryMock.

**[11:04]** Eu vou passar ele lá pro nosso teste. Object. Ok. Belezinha. E aí, eu vou ter que fazer o mock desse cara também, né? Vou ter que vir aqui. Tem que passar esses IDs aqui lá pra cima. E aí, aqui eu passo o mock desse cara, que é o... Opa! Na verdade, é o CategoryRepositoryMock. Setup. Opa! Só um setup. E aí, vou fazer o setup ali no GetList. E aí, qualquer coisa que ele retornar aqui, it.isAny qualquer lista, né? Lista de videos.

**[11:52]** Lista de videos que ele retornar aqui. Com qualquer CancellationToken. it.isAny Cancellation CancellationToken. Qualquer CancellationToken. Mas toda hora eu tô apertando pra salvar e tá abrindo a telinha de salvar de outro arquivo. Ok até aqui. Setup. Então, ReturnsAsync. E o que ele vai retornar vai ser o nosso cara aqui. Exemplos, Categories, IDs.

**[12:40]** Pra validação passar. Então, pelo menos a gente até tem, né? Uma validação passando também pra testar os dois, né? Um que a validação quebra, um que a validação passa. Vamos abrir essa galera toda aqui novamente. ... E rodou. Belezinha, né? E outro carinha que eu preciso testar aqui é o nosso repositório, né? CategoryRepositoryMock.verify pra verificar se ele chamou aquilo que eu coloquei lá em cima, né? Vou dar um VerifyAll aqui. VerifyAll. E no de baixo a mesma coisa. Por que VerifyAll? Ele vai verificar se ele executou o mock que eu havia colocado ali em cima. Porque vai que ele não executou por algum motivo?

**[13:32]** É, esse carinha aqui a gente já dá ele aqui, né? Só pra garantir. ... Mas a gente não precisava. Opa, na verdade aqui eu quebrei, né? ... Vamos ver novamente se tá tudo passando bonitinho. Vou dar esses testes. E aí a gente fecha. ... Vamos ver. E belezinha. Opa, esse aqui deu um erro. ...

---

← [Teste em da validação se as categorias existem](../m16-videos-use-cases/f336-m16-a13-teste-em-da-validacao-se-as-categorias-existem.md) · [Teste do relacionamento com genres no use case CreateVideo](../m16-videos-use-cases/f336-m16-a15-teste-do-relacionamento-com-genres-no-use-case.md) →
