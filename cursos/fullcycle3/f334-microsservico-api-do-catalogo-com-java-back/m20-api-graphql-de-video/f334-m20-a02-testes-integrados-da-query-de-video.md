---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de video"
aula: 2
titulo: "Testes integrados da query de video"
duracao: "12:56"
status: transcrita
conteudo_id: 12666
video_id: "2cae6bcd-33fb-4120-b5aa-2f4b85b80230"
temas: []
---

# Testes integrados da query de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de video](f334-m20-api-graphql-de-video.md)

← [Criando o schema do graphql e o video gateway em memória](../m20-api-graphql-de-video/f334-m20-a01-criando-o-schema-do-graphql-e-o-video-gateway-em.md) · [Implementando a query de video](../m20-api-graphql-de-video/f334-m20-a03-implementando-a-query-de-video.md) →

## Transcrição

**[00:00]** Bom, agora que a gente tem o nosso GraphQL configurado, precisamos fazer os resolvers, para resolver cada um dos atributos e também das associações. Mas antes vamos começar com os testes. Nada melhor do que começar com os testes, garantir que a camada de teste está bem feita, para depois fazer a implementação e o ciclo até ficar verde então vamos lá vou copiar o gênero aqui gente e vou chamar de videoGraphQL eu vou aproveitar lá no controller e já vou pegar esse link e já vou criar um controller aqui pro videoGraphQL também só que daí eu vou limpar ele vou deixar ele ele sem nada, depois a gente trabalha aqui.

**[00:46]** É só pra já deixar o link certo aqui, o Video GraphQL Controller. Beleza. Categories Types. Beleza, isso aqui eu já até posso deixar aqui, e na verdade não vai ser só categorias, vai ser relations type mockbin, então list, video, use case e o resto eu vou tirar, tá? Vou deixar só o list video aqui list video use case. given default arguments, when called listVideos, should return. E given custom arguments, beleza? Esse aqui já é mutation, vou apagar as mutations.

**[01:34]** A gente vai focar nas consultas agora. Então, given default arguments, when called listVideos, should return. Expected videos. Tá, vamos lá vamos lá então list video use case output deixa eu ver o que que ele tem id title description published year launched rating video trailer banner também papapa tudo que a gente precisa. Só faltou aqui eu acho o createdAt, o updatedAt e o opened. Vamos dar uma olhada aqui no que a gente colocou na query. Fazer splitWrite, aqui ó id, title, description year launched rating vou colocar do mesmo jeito ali só pra ser mais fácil então year launched, rating duration faltou duration aqui então load duration e o year launched não é obrigatório, então vou convertir ele para integer, open ed published vídeo trailer banner também também ralph cast members na catagora e catagora e sair de cast members aí chamas aí e aí por último createdAds e updatedAds

**[03:28]** show de bola, agora sim agora vamos só arrumar aqui, então id title description year launched o year launched na verdade o year launched ele é sim obrigatório, porque a gente só está exibindo os que estão como publicado e para publicar é uma regra de negócio. Então o year launched ele é sim obrigatório. Então a gente pode deixar assim. Year launched rating. Cadê? Rating. Published, na verdade, Year Launched, Rating, Duration, ah tá, então eu tenho aqui o Duration, Published, na verdade o Opened primeiro, que o duration está reclamando aqui ele é do tipo double aqui está float double duration open the published vídeo, categoria aí vem o vídeo.createdjet vídeo.updatedjet beleza, então ajustado, já estamos devolvendo tudo que a gente precisa deixa eu abrir esse aqui, vou manter esse aqui na lateral pra nos ajudar na construção do teste então renomear aqui pra expected vídeos e aí a gente vai ter aqui ó, Java 21 e System vai ser nulo, ele é do tipo Integer, cadê? year launch, aí vem o cast members, cast members, categories e por fim, gêneras.

**[05:55]** Beleza, temos tudo aqui, list, vídeo, vai retornar esses caras, aqui vai ser vídeos e a gente vai fazer a query inteira aqui. Então, id, title, description, na verdade é mais fácil fazer isso aqui, copiar, colar aqui, dar os tabs e eu vou selecionar dois pontos, boa. Então agora a gente já tem tudo aqui, vamos executar a query, vamos buscar os vídeos, converter para list video use case output e chamar de actual videos beleza size contains all aqui é list video use case e aqui é list, video, use case capture, é que a gente está verificando que o page veio igual, o per page, oêneras, temos que verificar esse cara aqui, ah tá, beleza, tá nulo ali

**[07:49]** e qualquer um outro o Rating, faltou o Rating só, então vamos verificar o Rating Rating, show de bola e aí a diferença aqui embaixo na verdade é que a gente tem os parâmetros então tá então deixa eu copiar esses casos aqui e vou atualizar isso baixo e o category eu vou colocar como cenário 12 2012 is already defined aqui é o expected videos deixa eu trazer esse beleza e o rating vou trazer o livre beleza, beleza beleza beleza aqui list video use case expected videos aqui agora a query modifica então uma coisa que faltou foi passar esses caras não faltou beleza vamos trazer então essa qual é ele em ter aqui aqui é vídeos qual é o vídeo deixa eu parar aqui porque

**[09:36]** acho que não vai precisar mais ou talvez vamos só trazer em plantinha bem plantinho aqui. Search, page, per page, search, direction. Aí vem categories, mas antes de categories vem na verdade virgula vem os gêneros depois quer dizer antes vem o rating e o yearlaunched então rating e yearlaunched só que ele é do tipoza. Então vamos trazer aqui, ó. Rating. Rating é igual a isso. por fim castMembers é igual a variável e gêneros é igual a variável aqui, beleza.

**[11:03]** Então estamos passando tudo. Depois, variable, então, genres, expected genres e expected cast members, cast members, e aí tem também o RATING, EXPECTED RATING e tem também o YEAR LAUNCHED EXPECTED YEAR LAUNCHED, é isso, deixa eu ver aqui, RATING, é, acho que é isso, aqui então é vídeos, list video use case output, vamos anuminar esse aqui para actual videos, e comparar com o expected videos, o expected videos list video use case do list video use case e beleza, então é isso, acho que fizemos o TDD corretamente o objetivo dos dois testes era garantir contrato basicamente que o que a gente está passando primeiro garantir os valores default depois garantir os valores que a gente está passando customizados por variáveis, e também ver as respostas, né, fazer um buscar todas as propriedades, garantir que está sendo feito o bind correto porque o output está retornando.

**[12:37]** Show de bola? Então agora na próxima aula a gente vai fazer a implementação mesmo, e garantir que de fato tudo está passando. Isso aqui aparentemente a gente nem está usando, então né? Tirar daqui. É isso então.

---

← [Criando o schema do graphql e o video gateway em memória](../m20-api-graphql-de-video/f334-m20-a01-criando-o-schema-do-graphql-e-o-video-gateway-em.md) · [Implementando a query de video](../m20-api-graphql-de-video/f334-m20-a03-implementando-a-query-de-video.md) →
