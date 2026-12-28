---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 8
titulo: "Sobre carregamento de dados sob demanda em GraphQL"
duracao: "04:28"
status: transcrita
conteudo_id: 12807
video_id: "a1890543-4e8a-4e10-9415-7d2a80b1fc86"
temas: []
---

# Sobre carregamento de dados sob demanda em GraphQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Implementação da query SearchVideo](../m20-api-graphql-video/f337-m20-a07-implementacao-da-query-searchvideo.md) · [Implementação de Custom Resolvers](../m20-api-graphql-video/f337-m20-a09-implementacao-de-custom-resolvers.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós faremos um teste manual, nós verificaremos se a nossa API GraphQL está funcionando corretamente, e nós também falaremos sobre um problema bastante comum quando nós estamos desenvolvendo esse tipo de API, quando nós estamos trabalhando com GraphQL, beleza? Vamos aqui primeiramente atualizar o nosso Elasticsearch para que a gente tenha pelo menos um documento de exemplo para que a gente consiga testar. Por isso eu já estou aqui com o DevTools do nosso Kibana aberto, e eu tenho um exemplo de um vídeo aqui, que eu já defini o JSON, já defini todos os campos, tá? Nesse documento eu tenho um gênero associado, uma categoria associada e um Cast Member associado. Bom, eu vou executar aqui este comando, nós temos aqui o comando de atualizado, porque eu já havia na verdade criado esse documento antes para testar, mas agora eu estou mostrando aqui que nós temos esse documento de fato com essas informações, e assim nós podemos aqui navegar até a nossa API GraphQL, eu já deixei a aplicação rodando, os containers já estão todos rodando, então eu já tenho aqui o meu ambiente sandbox preparado. E eu coloquei aqui uma query com todos os campos que nós estamos expondo para verificar se nós iremos receber essas informações de volta, eu não estou aqui definindo nenhum parâmetro de busca, nem de ordenação, e nada do tipo, já que nós também verificamos isso lá nos nossos testes end-to-end. Então vamos rodar aqui este comando, e beleza, temos aqui as informações de paginação default, current page 1, per page 10, total 1, e nós temos aqui o nosso item, com todas as informações, nós podemos aqui verificar cada um dos campos, e todos eles estão presentes, inclusive das nossas entidades associadas, dos nossos agregados associados a vídeo.

**[01:46]** Bom, o problema que eu mencionei é o seguinte, imagine que chegue para nós aqui o seguinte requerimento, agora nós queremos além de listar todas essas informações, de expor todas as informações de vídeo, nós queremos também expor as categorias relacionadas a cada um dos gêneros que nós temos aqui associados a esse vídeo. Então se nós lembrarmos, nós temos aqui um relacionamento entre gêneros e categorias, apesar de nós termos também aqui um relacionamento de filme ou de vídeo com categorias, mas nós temos também de gêneros com categorias. Imagine que por algum motivo, um dos nossos clientes, um dos nossos consumidores, eles desejam receber também essas categorias associadas a cada um dos gêneros, e eles desejariam receber algo do tipo categorias, e que eles gostariam de receber id e name. Bom, é claro que nós temos um erro aqui, porque nós não temos este campo, mas se nós tivéssemos esse cenário, qual seria a nossa solução?

**[02:42]** Bom, nós poderíamos pensar aqui no primeiro momento, em trabalhar aqui no nosso getVideosAsync, no nosso API Adapter, onde nós além de enviarmos um input para o nosso searchVideos useCase, nós também enviaremos um input para o nosso useCase getGeneratedById. Então nós pegaremos todos os id, todos os gêneros e id associados àquele vídeo, aos vídeos que nós recebemos como retorno, e iremos então consultar o useCase de getGeneratedById. O problema que nós teríamos é que, primeiro a complexidade, que nós teríamos que coletar esses id, e depois chamar o getGeneratedById, e depois montar o nosso output, mas além disso nós teríamos também um problema de performance, porque às vezes é algo que nem será muito requisitado pelos nossos usuários, é um cenário bastante específico, e todas as vezes nós estamos carregando informações adicionais, nós estamos indo mais de uma vez buscar informação no Elasticsearch, sendo que na maioria dos casos não é necessário.

**[03:46]** E um dos benefícios que nós temos com o GraphQL é nós carregarmos dados, informações sob demanda. Então quando o usuário pede uma informação, nós trazemos aquela informação. Se ele pede mais informações, se nós precisarmos de ir até algum outro serviço, de consultar um outro banco de dados, nós fazemos isso, mas o ideal é que isso seja feito sob demanda. O ideal é que a gente consiga implementar algo do tipo Lazy Loading, por exemplo, aqui nos campos que nós estamos expondo, beleza? Nós veremos aqui a melhor forma de nós resolvermos isso, é uma forma bastante prática, mais simples do que você possa estar imaginando, porém nós faremos isso na nossa próxima aula. Eu espero que você esteja gostando, vejo você lá!

---

← [Implementação da query SearchVideo](../m20-api-graphql-video/f337-m20-a07-implementacao-da-query-searchvideo.md) · [Implementação de Custom Resolvers](../m20-api-graphql-video/f337-m20-a09-implementacao-de-custom-resolvers.md) →
