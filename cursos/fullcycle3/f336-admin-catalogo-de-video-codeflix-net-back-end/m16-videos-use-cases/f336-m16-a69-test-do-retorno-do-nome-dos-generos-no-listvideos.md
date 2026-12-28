---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 69
titulo: "Test do retorno do nome dos gêneros no ListVideos"
duracao: "14:47"
status: transcrita
conteudo_id: 10126
video_id: "a6f3b41f-678d-4e37-9958-8a63c7b633ea"
temas: []
---

# Test do retorno do nome dos gêneros no ListVideos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando os nomes das categorias no resultado do ListVideos](../m16-videos-use-cases/f336-m16-a68-implementando-os-nomes-das-categorias-no.md) · [Implementar retorno do nome dos gêneros no ListVideos](../m16-videos-use-cases/f336-m16-a70-implementar-retorno-do-nome-dos-generos-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula, a gente adicionou os nomes das categorias também no nosso Output. E nessa aula aqui, a gente vai focar então em adicionar os nomes também dos gêneros, né? Então, a gente vai refazer tudo o que a gente fez ali com categorias para os gêneros também. Então, vamos lá. Primeiro passo, a gente vai lá no nosso teste, ListeVideosTeste, né? A gente mantém esse mesmo teste aqui, ListeVideosReferelations, ele vai servir para todos. Então, vamos vir aqui embaixo. Na verdade, aqui a gente vai precisar, além do AsSimpleCategory, a gente vai precisar também do AsSimpleGenerals. Vamos lá então. Vamos pegar esse cara aqui, GetVideoProperties. Ok, para cada vídeo, ele passou e criou uma categoria. Então, agora vamos também criar um gênero para cada vídeo.

**[00:47]** Vamos lá, para cada vídeo que eu passar. Vídeo, RemoveAllGêneros, ok. Quantidade de gêneros, aí ele vai pegar o nome do gênero também, beleza. Quanto menor a quantidade de gêneros, ele vai criar um gênero por vez. Gênero aqui, GetAsSimpleGênero, e aí adiciona aqui um gênero, e adiciona aqui também, né? Na verdade, aqui, AddGênero, e manda o ID daquele gênero.

**[01:34]** Gênero.id, porém, não, o problema, a gente não tem o GetAsSimpleGênero, então vamos lá nele. Vamos gerar esse cara, mas a gente gera ele aqui, vamos só ver se a gente gerou da categoria aqui também. Então, o de gênero também a gente vai gerar aqui, vamos lá no nosso Solution. E aí a gente pode ir lá nos testes de gênero mesmo, né? Pegar uma base ali nele. Na verdade, nos testes. Integration, End-to-End-Test. Application, Gênero. Tchan tchan tchan, ListGênero aqui, na verdade o comum aqui, né? Já vai ter. Então, ok, o GetValidName, GetAsSimpleGênero, vai ser só um booleano, não vai ser de categoria, não.

**[02:27]** Tchan tchan tchan, beleza. Pode ser exatamente esse cara aqui. Já, já, essa categoria a gente não vai precisar, então, acho que tá esses dois carinhas aqui já. Já vai tá ok, vamos voltar lá no nosso teste do vídeo, esse cara aqui. Então, a gente gera esse cara, GenerateMethod, ok. Pode ser privado mesmo, né? Private. Aí ele vai retornar, na verdade, um Gênero. Gênero. E aqui, como que a gente tá colocando esses caras mesmo, deixa eu só pegar aqui em cima, DomainEntities. DomainEntities.gênero, DomainEntities.gênero. GetAsSimpleGênero, beleza. E aí aqui, ele vai gerar de fato. Mas aí aqui a gente vai precisar daqueles métodos que a gente criou, que a gente copiou, na verdade.

**[03:14]** GetValidName, isso aqui, isso mesmo. Então, perfeito. Aqui até, Gênero, né? NewGênero, GetValidName. IsActive, ok. E aqui a gente pode deixar ele gerando, né, bem booleando mesmo, sem esses caras aqui, que a gente não vai precisar não. Aqui não vou precisar adicionar, isso aqui. Aqui eu já posso dar esse return e alterar aqui para uma expression. Fazer a expression, beleza. E aqui, pra simplificar a sintaxe, eu posso só arrancar esse cara daqui. Boa. O IsActive também não vou precisar. E aqui eu só tenho que ver se ele tá pegando certo, é DomainEntities, né?

**[04:02]** DomainEntities, ok. Vamos colocar lá. DomainEntities, perfeito. GetExampleGênero, retorna o novo gênero aqui. E o que ele tá reclamando? AriseDefineDomainRecord, GetExampleGênero. Ah, verdade, né? É o mesmo, exatamente igual. Então, vamos sair daqui. Na verdade, aqui, eu vou pegar esse cara aqui, pegar todo esse método aqui, e a gente vai jogar ele lá pra cima. E aqui pra baixo, aqui pode ser Private até. Private, a gente não vai usar esse aqui fora daqui. Private. Vou pegar esse método aqui pra cima.

**[04:50]** GetExampleVideosList, beleza. Mas aí tem o GetExampleVideosListWithRelations, né? Esse cara aqui. GetExampleVideosListWithRelations, ok. E tentar esses dois carinhas aqui, beleza. Esse carinha aqui não vai ficar tão bonito, mas é a maneira mais fácil de a gente fazer pra ele retornar junto ali os vídeos, categorias, etc. Então, vamos lá. ItemsQuantityToBeCreated, beleza. Aqui no gênero, ele já conseguiu pegar um gênero, ele já adicionou um gênero também, perfeito. E aqui, GetVariableCategoryName, a gente pode mudar isso aqui tudo pra Private. Na verdade, a gente pode arrancar, porque aí ele já fica Private pro Default.

**[05:35]** Arrancar também. Arrancar também, tchã tchã tchã. Arrancar também. Arrancar também, e fechou. Perfeito, então. Então agora a gente já tá gerando os gêneros também. Gênero aqui, ele vai pegar, e aqui... Ah tá, que isso. Gêneros, Add, e adiciona um gênero. Só que ele ainda não tem um gênero, né. Vamos voltar aqui em cima e criar. Uma lista de Domain Dentist. Gênero. Perfeito, e aí a gente chama de Gêneros. Gêneros. Ok. Gêneros aqui, a gente adiciona. E a gente já coloca aqui também que, bom, vai retornar um gênero.

**[06:21]** Uma lista de gêneros. Tchã tchã Gênero. Ok, e aí a gente chama de Gêneros. E aí lá no retorno, a gente coloca os gêneros também. Gêneros. Opa. Gêneros. Bom, perfeito. Está retornando gêneros agora também. Vamos voltar ao nosso teste. Liste o vídeo do teste. Agora então a gente pega aqui também os gêneros. Gêneros.

**[07:07]** A gente vai acabar fazendo algo estranho. A gente parecia o que ele já fez, né. A gente pega os IDs aqui. A gente vai fazer a mesma coisa. Pegar os IDs também, só que dos gêneros. Var. Related, não. Agora a gente pode pegar igual. Vamos fazer igual aqui também. Example. Gêneros. Example. Gêneros. Ids. Vamos ser igual ao nosso Example. Gêneros. Select. Aí a gente faz um true list. Na verdade um true list aqui já. Result. Ok. Acho que a gente pode deixar uma linha só.

**[07:54]** Example. Select. Pegou o ID. Pegou o true list. Categorias e repositórios. Agora a gente vai precisar dos gêneros e repositórios também. Só que o gêneros ele ainda não tem GetListByIds. Vai ser a primeira vez que a gente vai usar. Então a gente vai ter que criar esse GetListByIds também nele. Só que então vamos criar aqui o nosso repositório de gêneros. Já aqui para os nossos testes. Mock. Gêneros. Repositório. Trazer aqui, importar ele. Gênero e repositório já está aqui. Então vamos lá. Também aqui vai ser gênero e repositório.

**[08:45]** Aqui a gente acaba criando o gênero e repositório. Underline. Gênero e repositório igual ao NewMock. Gênero e repositório. E aí aqui a gente adiciona esse cara também. Underline. Gênero e repositório. Ok. Já reclamou, né? Porque realmente ele não vai receber. Mas aí aqui no nosso teste, no nosso WithRelationsTest, né? A gente vem aqui no teste, a gente já está mockando a categoria. A gente vai mockar agora também o gênero. Gênero e repositório. Setup. E aí aqui a gente vai fazer ele retornar. ReturnsAsync.

**[09:31]** Esse a gente já sabe. ReturnsAsync. Engraçado que eu não estou deixando escrever. Acho que primeiro eu vou ter que montar o setup ali. Pra ele deixar. Mas vamos lá então no setup. No setup aqui a gente tem o nosso repository. Repository. E aí vai ser o repository. Repository. E aí a gente não tem. Vai ser exatamente igual ao de cima. Vai ser o getList. Ah, a gente tem sim na verdade. Ah não, tem getIdsListByIds. Vai ser o get ListByIds. E aí esse cara, ele vai receber dois itens aqui.

**[10:17]** Um dos itens vai ser a lista de ids. Por enquanto a gente põe um isN aqui. Só pra gente fechar o próximo ali. Só que o isN vai ser a lista de ids. Na verdade é list. ListByIds. Beleza. Se eu não me engano é um... Vai ser o primeiro parâmetro que ele recebe. O segundo parâmetro vai ser um it. isNCancellationToken. Ok, o segundo vai ser esse cancellation token. E aí ao final, recebendo esses dois caras, opa, isNCancellationToken. Ele está reclamando ali porque realmente não existe ainda.

**[11:04]** Ponto. Returns. Async. Returns.Async. Returns.ExampleGenres. Ok. E esse carinha aqui, eu tinha colocado it.isN, mas na verdade ele é um it.is. Porque, novamente, ele vai receber uma lista de ids dos gêneros. E eu preciso verificar se essa lista é exatamente igual a lista que que a gente tem, né? A lista dos gêneros. Então esse list, que eu ganho aqui. List.all. Eu verifico, né? ExampleGenerals.ids Contém, se está contido aqui, todos. E se o nosso list.count bate com o nosso ExampleGenerals.ids .count Vou só quebrar aqui esse cara então.

**[12:02]** Esse aqui é um, esse aqui é outro. Só, identar também vai ficar um pouco mais fácil. E, belezinha. Aqui eu poderia até fazer isso, né? Assim, talvez. Assim fica melhor, eu acho. Beleza. Na verdade, como estava, vai ficar mais fácil ver, né? Aí, beleza. Returns.ExampleGenerals. Aí já tem que bater. Está reclamando aqui porque não existe esse cara ainda. Beleza. Aí, bom. A gente vai precisar fazer uma servição desses carinhas. Então, igual a gente fez aqui nessa categoria, a gente vai fazer também. Mas antes, eu vou só colocar aqui, para confirmar que chamou aquele cara que a gente criou, né?

**[12:47]** Que é o GeneralRepository.VerifyAll E aí já vai verificar tudo, né? E aí agora sim, a gente vem aqui, verificando o Generals também. Aí, a gente vai dar um ctrl-c aqui, vai ser bem parecido. OutputItem.Generals A gente dá um toList aí, para cada relacionamento, né? A gente pega aqui o Example. Eu vou só anomenar para Example mesmo. ExamplesCategories. Na verdade, ele vai ser ExamplesGenerals. ExamplesGenerals. E aí eu procuro o Gema que tem o id, né? Que é o id que vem no relacionamento. Uma vez que eu achei ele, então o Example não pode ser nulo. ExampleShouldNotBeNull.

**[13:33]** E o Relation.Name tem que bater com o Example, né? Example.Name E é isso. E aí a gente pode tirar esse cara daqui. OutputGemAsId a gente não precisa mais. Depois a gente vai tirar também o nosso CacheMembers. Mas até aqui o teste está aqui. Está ok. Belezinha, está quebrando aqui, está quebrando ali em cima, né? Se a gente vier aqui no TestExplorer, isso não está vazar? Cadê? Cadê os carinhas que a gente usou a última vez? Vou só pegar aqui o ListVideos. Esse cara aqui. WithRelations, vou dar o Run. Opa!

**[14:29]** Tem buildErrors, é o que a gente esperava mesmo, aqueles dois carinhas. E na próxima aula a gente parte para implementar. Nessa aula a gente fechou o teste, na próxima aula a gente parte para implementar. E aí a gente ajeita esses dois carinhas e já faz o que a gente precisa fazer, que é trazer também o nome dos gêneros no output. Beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Abração, valeu!

---

← [Implementando os nomes das categorias no resultado do ListVideos](../m16-videos-use-cases/f336-m16-a68-implementando-os-nomes-das-categorias-no.md) · [Implementar retorno do nome dos gêneros no ListVideos](../m16-videos-use-cases/f336-m16-a70-implementar-retorno-do-nome-dos-generos-no.md) →
