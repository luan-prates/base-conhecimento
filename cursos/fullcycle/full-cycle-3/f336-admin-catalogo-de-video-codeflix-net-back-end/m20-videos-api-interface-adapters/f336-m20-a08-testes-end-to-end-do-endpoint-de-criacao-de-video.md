---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 8
titulo: "Testes end to end do endpoint de criação de video para cenários de erro"
duracao: "07:34"
status: transcrita
conteudo_id: 10949
video_id: "b398cc1d-a1dd-4b09-b1bd-e9d3b60e64c5"
temas: []
---

# Testes end to end do endpoint de criação de video para cenários de erro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste end to end do endpoint de criação de video (com relacionamentos)](../m20-videos-api-interface-adapters/f336-m20-a07-teste-end-to-end-do-endpoint-de-criacao-de-video.md) · [Implementação do endpoint de criação de video](../m20-videos-api-interface-adapters/f336-m20-a09-implementacao-do-endpoint-de-criacao-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E na aula de hoje nós continuaremos com a implementação dos casos de teste end-to-end para o nosso endpoint de criação de vídeos. Então, nós iremos aqui na nossa classe CreateVideo API Test, onde nós estamos trabalhando desde as duas últimas aulas, nós adicionaremos um novo caso de teste. Então, criaremos aqui um método público, assíncrono, que retorna uma task, chamada createVideoWithInvalidGenericID será o nosso primeiro cenário de teste aqui para casos de EO vamos copiar aqui o fact e o trait para nós garantirmos que não vamos ter nenhum erro de digitação beleza vamos aqui substituir createVideoWithRelationships pelo nome válido que é o createVideoWithInvalidGenericID perfeito Bom, e aqui nós não precisamos configurar aqui as classes, as entidades relacionadas a vídeo, porque nós estamos interessados somente no cenário de erro. Nós vamos então copiar esse trecho de código onde nós estamos criando o nosso input, certo? E nós iremos também copiar esse trecho de código onde nós estamos chamando a nossa API. Porém, o nosso cenário aqui é o seguinte, nós precisamos enviar um gênero inválido, um id de um gênero que não existe no nosso banco de dados. Então, nós iremos criar uma variável chamada genryid, e essa variável genryid será um guide, new guide, será um novo guide aqui, que com certeza não está cadastrado no nosso banco de dados, até porque nós não cadastramos nenhum gênero nesse cenário específico de teste. E aqui no nosso input, nós vamos fazer o seguinte, input,

**[01:55]** ponto January's ID igual a uma nova lista de Guide passando o nosso January ID. Beleza, vou até renomear aqui January ID para Invalid Invalid January ID ID com D minúsculo, certo? Garantir o padrão. Beleza, dessa forma nós temos aqui de forma mais clara o que nós queremos armazenar com essa variável. E a primeira coisa que nós precisamos fazer é alterar aqui o retorno da nossa chamada. Porque ao invés de esperarmos receber um API response de videoModelOutput, nós esperamos um problemDetails, certo? E agora com esse problemDetails aqui nós podemos fazer o seguinte. Primeiro nós vamos verificar que o nosso response não deve ser nulo. Segundo nós vamos verificar o nosso status code e esse status code ele deve ser vamos chamar aqui http status code 422 422 é o unprocessable entity então quando nós tivermos um erro aqui de relacionamento o status code de retorno de retorno é esse vamos colocar um ponto de exclamação aqui para dizer para o nosso compilador que esse response com certeza ele não é nulo aqui nesse nesse ponto do código agora nós vamos verificar se o nosso output também é diferente de nulo o nosso output ele não pode ser nulo nós vamos verificar qual que é o tipo da nossa mensagem de erro do nosso problem details então type should be should be

**[03:50]** E o tipo que nós definimos aqui para esses erros de relacionamento é Related Aggregate. Esse é o tipo de erro. E agora nós precisamos verificar qual que é a mensagem de erro. A mensagem de erro, vamos aqui no nosso Ocean Explorer, vamos até o nosso Use Case, Video, Create Video, Create Video, e nós vamos verificar qual que é a mensagem de erro quando nós não temos um relacionamento válido com gênero. Então, RelatedGermID or ID is not found. Vamos copiar esse trecho aqui de código. E aqui nós precisamos passar quais foram os IDs que nós não encontramos. Beleza. Vamos voltar aqui pra nossa classe de teste. Output. Agora nós precisamos verificar o detail, certo? Detail, should, be. E qual que é a mensagem de eu.

**[04:49]** Bom, agora nós podemos passar o nosso id que é o invalid genry id. Perfeito. Vamos só verificar aqui se temos alguma coisa depois do id. Temos um ponto, né? Então vamos colocar um ponto aqui pra garantir que nós não teremos nenhuma diferença na mensagem de erro. E pessoal, pra gênero era isso. Vamos copiar esse trecho de código e fazer a mesma coisa pra categoria e depois pra cast member. Vamos lá, copiando. Vamos só alterar aqui o nome do método para InvalidCategoryId. Vamos referenciar esse nome de método aqui no nosso fact. Ao invés de InvalidGenry, vamos chamar InvalidCategory. Beleza, vamos verificar se nós temos alguma outra coisa aqui para alterar. Sim.

**[05:46]** Nós não podemos chamar GermsId aqui, nós precisamos chamar CategoriesId. Agora nós estamos verificando CategoriesId aqui. E a mensagem de erro também vai ser diferente, com certeza. Então vamos copiar aqui a mensagem de erro para Categorias. Vamos copiar esse trecho aqui. E vamos colar aqui na nossa verificação. O nosso assert. Perfeito. Agora precisamos fazer a mesma coisa para CastMember, pessoal. Vamos renomear o nosso método para InvalidCastMemberId. Vamos referenciar aqui no nosso fact. Ao invés de CategoriesId, vamos setar o nosso CastMembersId. Ao invés dessa variável ser chamada InvalidCategoryId, nós chamaremos de InvalidCastMemberId. E a mensagem de erro com certeza é outra, então nós vamos lá no nosso CreateVideo, E vamos copiar aqui qual que é a mensagem de erro para membros de elenco. Copiei esse trecho e agora eu vou colar aqui. Mensagem de erro já correta, sendo verificada. Pessoal, o que se refere ao endpoint de criação de vídeo, eu acho que esses são os cenários mais importantes e que nós precisamos contemplar aqui nos testes de end-to-end. Então agora nós já temos todos os cenários que nós vamos testar para a criação de vídeos.

**[07:19]** E na próxima aula nós vamos poder criar de fato e finalmente o nosso endpoint para criação de vídeos e vamos poder executar para verificar se tudo está funcionando conforme esperado. Portanto vejo vocês na próxima aula.

---

← [Teste end to end do endpoint de criação de video (com relacionamentos)](../m20-videos-api-interface-adapters/f336-m20-a07-teste-end-to-end-do-endpoint-de-criacao-de-video.md) · [Implementação do endpoint de criação de video](../m20-videos-api-interface-adapters/f336-m20-a09-implementacao-do-endpoint-de-criacao-de-video.md) →
