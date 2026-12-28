---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Vídeo"
aula: 5
titulo: "Implementação do método GetVideo no CatalogClient"
duracao: "06:02"
status: transcrita
conteudo_id: 12859
video_id: "04e19202-2b84-4e06-9cda-75ad2bdca7cb"
temas: []
---

# Implementação do método GetVideo no CatalogClient

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Vídeo](f337-m21-cdc-agregado-de-video.md)

← [Testes e2e do consumidor](../m21-cdc-agregado-de-video/f337-m21-a04-testes-e2e-do-consumidor.md) · [Implementação do SaveVideoMessageHandler](../m21-cdc-agregado-de-video/f337-m21-a06-implementacao-do-savevideomessagehandler.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E nessa aula nós trabalharemos na classe Admin Catalog Client, onde nós implementaremos o método GetVideoAsync. Esse é o método que faz uma chamada HTTP à API do Admin do Catálogo de Vídeos. Nós precisamos dessas informações para persistir todo o agregado de vídeos lá no Elasticsearch. Beleza? Então vamos lá. Eu vou fechar aqui essa aba para melhorar um pouco a visualização. E aqui em primeiro lugar nós já teremos a nossa chamada. Nós vamos ter aqui a response, que vai ser igual a await. Client, assim como nós fizemos para o GetVideosAsync, iremos utilizar o GetFromJsonAsync, que é um método onde nós passamos o path da requisição e nós também formamos o tipo genérico para já haver a desearrealização dessa resposta. Nós teremos aqui também um DataWrapper e nós iremos utilizar a classe VideoOutputModel que nós criamos na aula anterior. Beleza? Teremos aqui agora o nosso path, que vai ser o seguinte, videos-id. E nós já temos aqui até uma ajuda do Copilot, né? Temos o path aqui e SerializationConfiguration, SnackCase SerializerOptions, que são as configurações de serialização que nós criamos, porque nós precisamos que o PropertyNamingPolicy seja o JSON e o SnackCasePolicy. Beleza? Então, passamos aqui também o CancellationToken. Temos um erro, porque nós precisamos de colocar aqui a keyword async. E, bom, nós poderíamos já retornar aqui o responseDataToVideo, mas, se nós lembrarmos da aula anterior, nós precisamos também obter os CastMembers lá do nosso Elasticsearch. Nós precisamos pegar aqui os IDs que nós recebemos

**[01:43]** dos CastMembers, para então consultar esses IDs no Elasticsearch, para que a gente tenha todas as informações dos CastMembers. Nós precisamos também da propriedade type, que indica se é diretor ou ator, e essa propriedade, ela não vem aqui no nosso response. Novamente, claro que nós poderíamos alterar a API do Admin do catálogo de vídeos, mas eu quero mostrar uma abordagem diferente aqui, porque muitas vezes nós não conseguimos alterar a fonte emissora de eventos, né? Então, vamos aqui fazer o seguinte, nós vamos precisar de declarar uma propriedade privada read-only, e nós precisamos aqui do nosso repository. Então, vamos chamar aqui CastMemberRepository, vamos dar o nome de CastMemberRepository, e vamos inicializar no próprio construtor.

**[02:31]** Beleza? Vamos aqui, agora, fazer uma chamada. Repository, nós precisamos aqui do getCastMembersByIDsAsync. E esse método não existe, nós não implementamos, né? Então, vamos aqui, já, simplesmente colocar a definição, que será getCastMembersByIDsAsync. Deixa eu pegar aqui o nome do método. Perfeito. Aqui nós vamos precisar passar os IDs, então, vamos fazer uma projeção do nosso response.data.CastMembers. Nós precisamos só do ID, então, nós utilizamos o select, vou chamar aqui de x mesmo, ID, e aqui nós podemos passar o nosso cancellation token. Perfeito, vamos colocar uma quebra de linha aqui dentro, e nós esperamos receber como retorno um IEnumerable de CastMembers. E aqui nós vamos passar esses CastMembers, transformados em array, pra dentro do nosso método toVideo. Beleza? Vamos, já, fazer a implementação, então, do getCastMembersByIDs. Não vou criar teste de integração, aqui, pra este método específico, tá? Mas, fique à vontade, aí, pra criar. Vou deixar, aqui, esse, a criação desse método, aí, por conta, por sua conta, né? Caso você queira exercitar, aí, os testes de integração. Então, vamos lá. Aqui, em Domain, nós precisamos alterar essa interface. Deixa eu só pegar, aqui, uma outra interface de exemplo. Vou pegar de gênero, que é onde nós temos getGenesByIDs. Então, beleza.

**[04:03]** Eu vou utilizar, aqui, a mesma base. Deixa eu só alterar o nome do método. Perfeito. Só que, aqui, ao invés de nós retornarmos gênero, nós vamos retornar CastMember. Beleza. Vamos, agora, navegar até o projeto data.es. Relaxe, search, porque, agora, nós precisamos de implementar este método. Então, vamos implementar, aqui, getCastMembersByIDs async. Só que, nós vamos utilizar, como base, esse mesmo método, porém, aqui, da parte de gêneros, né? Nós temos esse getGenesByIDs, que vai ser utilizado como base para o nosso getCastMembersByIDs. Beleza. Vamos colocar, aqui, o async. Ao invés de geneModel, nós utilizaremos CastMemberModel. Ótimo. Nós podemos remover, aqui, esses comentários, já que eu deixei os comentários só como atitude de documentação e curiosidade de uma outra forma que nós podemos utilizar para buscar por ID. Beleza. Agora, aqui, nós temos, já, o TrueEntity implementado, a partir do CastMemberModel. Então, acho que nós não precisamos alterar mais nada, aqui. Beleza. Deixa eu fechar essas outras classes. Voltando, aqui, para AdminCatalogClients, nós já temos, aqui, nenhum erro nessa linha 32 e 33, porém, aqui, tem um typo, né?

**[05:20]** Eu acabei colocando errado. Vamos importar o using. Deixa eu verificar, aqui, qual que é o erro que nós estamos tendo. Ah, sim, eu preciso do await, aqui, né? Esse método é um método assíncrono. Agora, sim. Agora, nós podemos chamar o TrueArray e, agora, nós já não temos mais nenhum erro, tá? Então, nós temos, aqui, o nosso getVideoAssync, onde nós obtemos o vídeo a partir da API do Admin Catalog de Vídeos, buscamos todas as informações de CastMembers, utilizando seus IDs lá no Elasticsearch e, então, transformamos o nosso ResponseData em um objeto do nosso domínio, um objeto do tipo vídeo. E, dessa forma, nós finalizamos mais uma aula. Espero que você tenha gostado. Vejo você na nossa próxima aula.

---

← [Testes e2e do consumidor](../m21-cdc-agregado-de-video/f337-m21-a04-testes-e2e-do-consumidor.md) · [Implementação do SaveVideoMessageHandler](../m21-cdc-agregado-de-video/f337-m21-a06-implementacao-do-savevideomessagehandler.md) →
