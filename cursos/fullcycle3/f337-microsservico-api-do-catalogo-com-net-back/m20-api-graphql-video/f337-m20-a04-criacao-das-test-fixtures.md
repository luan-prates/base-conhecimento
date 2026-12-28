---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 4
titulo: "Criação das Test Fixtures"
duracao: "05:01"
status: transcrita
conteudo_id: 12742
video_id: "e320b918-cae4-4b7c-bd9b-a3da6e01742a"
temas: []
---

# Criação das Test Fixtures

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Atualização do Schema no projeto de testes e2e](../m20-api-graphql-video/f337-m20-a03-atualizacao-do-schema-no-projeto-de-testes-e2e.md) · [Criação do arquivo SearchVideo.graphql para testes](../m20-api-graphql-video/f337-m20-a05-criacao-do-arquivo-searchvideo-graphql-para-testes.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós continuaremos a trabalhar no nosso projeto de testes end-to-end, porém agora configurando o nosso ambiente, preparando a nossa aplicação para que a gente consiga executar os nossos testes. Lembrando que para os testes end-to-end nós temos aqui tanto cenários para a nossa API GraphQL, como também para os nossos consumidores. E é por isso que nós temos uma terceira pasta, que é a pasta base, onde nós colocamos tudo aquilo que é comum, tanto para os consumidores, como para a nossa API GraphQL. Beleza? Temos aqui a pasta feature, onde nós temos, por exemplo, JanuaryTestFeatureBase. E se nós se lembrarmos, nós temos aqui a criação do nosso WebAppFactory, nós criamos um client, nós criamos o nosso DataGenerator, obtemos uma instância do Elastic Client e criamos o índice de gênero. Além disso, ao dar um dispose nessa classe, nós excluímos o índice de gênero. Temos aqui também alguns métodos auxiliares, que nós utilizaremos tanto para os testes do consumidor, como para os testes da API GraphQL. Bom, para vídeo, nós precisamos exatamente da mesma coisa e é por isso que nós vamos copiar o conteúdo dessa classe, o conteúdo dessa feature, e vamos adicioná-la em uma nova classe. Então, deixa eu aqui adicionar uma classe na pasta feature com o nome VideoTestFeatureBase, seguindo o mesmo padrão de nomenclatura. Beleza, agora vamos fazer uma substituição, onde nós tivermos CastMembers, nós vamos substituir por Video. Na verdade, não CastMember, né? Nós copiamos de January, da classe de gênero, então nós vamos substituir January por Video.

**[01:40]** Vamos dar um replaceAll, vamos importar todos os usings e beleza, nós já não temos mais nenhum erro aqui. Nós podemos observar que agora o nosso DataGenerator referencia VideoDataGenerator, nós temos aqui a criação do índice de vídeo, temos a exclusão do índice de vídeo, e agora os nossos testes aqui, ou melhor dizendo, os nossos métodos auxiliares, eles referenciam o VideoModel. Perfeito, temos aqui a nossa FeatureBase. Agora nós vamos navegar para dentro da pasta GraphQL, onde nós observaremos que nós temos aqui, por exemplo, para Search January, nós temos uma outra testFeature, onde nós colocamos algo que é específico dos testes de gênero, tá?

**[02:25]** Vou pegar um outro exemplo, porque aqui em January nós temos testes para mais de uma API, para mais de um endpoint, vamos dizer assim, para mais de uma operação, então nós acabamos criando aqui uma comum, mas se nós observarmos CastMember, nós temos simplesmente SearchCastMember, que é similar ao que nós teremos para vídeo, e nós vamos ter aqui essa SearchCastMember testFeature, onde nós temos uma referência ao nosso catálogo client, porque é algo que nós precisamos somente para os testes da nossa API GraphQL, e não precisamos disso para o nosso consumidor. É por isso que nós temos essa feature aqui, específica para a nossa API GraphQL, beleza? Novamente, utilizaremos a mesma abordagem, então vou copiar aqui todo esse conteúdo, vou criar uma nova pasta dentro de GraphQL, que será a pasta vídeo, vídeos, né, para manter no plural, seguindo a mesma nomenclatura, teremos aqui um outro diretório, que será o diretório searchVideo, beleza?

**[03:25]** E aqui dentro teremos duas classes, searchVideoTestFeature, e teremos também searchVideo, searchVideoTest, beleza? Aqui na nossa feature nós vamos colar o conteúdo que nós copiamos, e vamos fazer aquela substituição, sempre que nós tivermos CastMember, neste caso, nós vamos substituir por vídeo, vamos dar um replaceAll, vamos verificar se nós temos ocorrências no plural, ou com a primeira letra minúscula temos, então vamos substituir aqui de forma apropriada, beleza? Vamos importar aqui todos os uses que nós precisamos importar, e aqui nós precisamos de um alias, apontando para os DTOs do nosso repositório, por isso nós iremos aqui ter um useRepositoryDTOs, é igual a fcCodeFreelicsCatalogDomainRepositoryDTOs Perfeito, agora já não temos mais aqui aquele erro, porém nós temos um erro aqui em CloneVideosListOrdered, provavelmente porque nós estamos esperando uma lista, então nós podemos aqui também converter para lista dessa forma, porque nós não precisamos aqui, necessariamente, de utilizar uma interface, tá? Beleza, já temos aqui a nossa feature, e agora nós podemos referenciá-la lá no nosso projeto de testes, podemos começar de fato a trabalhar nos nossos testes, tá? Porém, nós faremos isso na nossa próxima aula, eu espero que você esteja gostando, nós nos vemos lá!

---

← [Atualização do Schema no projeto de testes e2e](../m20-api-graphql-video/f337-m20-a03-atualizacao-do-schema-no-projeto-de-testes-e2e.md) · [Criação do arquivo SearchVideo.graphql para testes](../m20-api-graphql-video/f337-m20-a05-criacao-do-arquivo-searchvideo-graphql-para-testes.md) →
