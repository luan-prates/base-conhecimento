---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Vídeo"
aula: 2
titulo: "Fixture base para testes integrados de Video"
duracao: "04:21"
status: transcrita
conteudo_id: 12732
video_id: "b698cb2b-4ce1-48b7-8ef3-f11ff32cf5ca"
temas: []
---

# Fixture base para testes integrados de Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Vídeo](f337-m19-gateway-de-video.md)

← [Introdução ao módulo e criação do índice de Video](../m19-gateway-de-video/f337-m19-a01-introducao-ao-modulo-e-criacao-do-indice-de-video.md) · [Testes de Integração do SaveVideo](../m19-gateway-de-video/f337-m19-a03-testes-de-integracao-do-savevideo.md) →

## Transcrição

**[00:00]** Olá seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós criaremos a Feature Base para os nossos testes de integração relacionados a vídeo. Vamos dar uma olhada aqui na Feature Base de Django para nós termos uma referência. Nós temos aqui Django Test Feature onde nós temos duas propriedades, o Elastic Client e o Data Generator. Então esse Elastic Client é muito importante para permitir que a gente salve ali no Elasticsearch alguns documentos como teste que sirvam como massa de teste. Nós temos aqui o Data Generator que evidentemente como o próprio Nando diz nos auxilia com a geração desses dados para teste. Então nós primeiro utilizamos o Data Generator para obtermos uma lista aqui de vídeos por exemplo de vídeo model. Então nós enviamos essa lista de vídeo model para o Elasticsearch através desse Elastic Client. E aqui no consultor nós fazemos uma instanciação, na verdade nós obtemos aqui o nosso Elastic Client a partir do Service Provider definido dentro dessa Base Feature que nós já criamos no começo do curso e nós em seguida instanciamos o nosso Data Generator, aqui no caso o Data Generator e depois nós criamos o nosso índice. Então nós garantimos que o índice esteja criado lá no Elasticsearch. Nós temos um método para excluir também todos os documentos de gênero. Então após cada cenário nós garantimos que todos os documentos sejam excluídos para nós termos ali mais controle sobre o ambiente, sobre o nosso, sobre o estado do Elastic Client quando nós estivermos, ou melhor dizendo, do Elasticsearch quando nós estivermos executando os nossos testes. Nós temos aqui também um GetGeneratedModelList que gera essa lista aí de exemplo para nós termos ali alguns documentos como exemplo no Elasticsearch

**[01:44]** para nós por exemplo realizarmos uma busca ou para nós realizarmos uma exclusão e nós temos aqui o método dispose que garante que o índice seja excluído. Lembrando que esse dispose era chamado, claro, quando esse DreamTestFeature estiver sendo feito o dispose dessa classe e isso acontece somente depois que todos os testes relacionados a essa feature que pertencem a essa collection aqui, DreamTestFeatureCollection sejam executados. Então é por isso que nós colocamos aqui essa exclusão do índice de gênero dentro do dispose da feature. Então beleza, nós já temos aqui a nossa base agora nós faremos algo muito semelhante para o vídeo, porque a lógica é a mesma. Então nós teremos aqui primeiro a pasta vídeo, depois dentro de vídeo nós teremos como e em seguida nós teremos a classe vídeo-teste-feature e eu vou inclusive aqui pegar a implementação para nós ganharmos tempo, já que é uma classe baseada nessa classe de gênero, com a mesma implementação basicamente.

**[02:49]** Então vamos importar todos os usings aqui, nós temos um getVideoModelList que não está definido, então nós vamos criar este método também sem nenhum problema, nós podemos fazer da seguinte forma, vamos utilizar aqui o nosso getVideoList, esse método aqui getVideoList e nós vamos passar o count e nós vamos aqui utilizar ao invés desse newVideoModel nós vamos utilizar videoModelFromEntity, que é um método que nós ainda iremos implementar. Esse vídeoModel, lembrando, é o módulo que é salvo lá no Elasticsearch, não é o módulo lá do nosso domínio. Então nós vamos ter esse método fromEntity que recebe o vídeo do nosso domínio e transforma nesse vídeoModel do Elasticsearch, é por isso que nós utilizamos ele aqui.

**[03:47]** Então quando nós implementarmos esse fromEntity nós já não teremos mais esse erro. Voltando para o vídeo-teste-feature, nós temos aqui agora sem nenhum erro, nós temos o deleteAll, temos também o dispose e além disso precisamos de uma CollectionDefinition, que eu vou colocar aqui também, que não tem nenhum segredo, vídeo-teste-feature-collection, que implementa a collection-feature de vídeo-teste-feature. E beleza, essa daqui é a nossa feature, ela será utilizada em todos os testes que nós criaremos de agora em diante. Eu espero que você esteja gostando, que você esteja animado e vejo você na nossa próxima aula.

---

← [Introdução ao módulo e criação do índice de Video](../m19-gateway-de-video/f337-m19-a01-introducao-ao-modulo-e-criacao-do-indice-de-video.md) · [Testes de Integração do SaveVideo](../m19-gateway-de-video/f337-m19-a03-testes-de-integracao-do-savevideo.md) →
