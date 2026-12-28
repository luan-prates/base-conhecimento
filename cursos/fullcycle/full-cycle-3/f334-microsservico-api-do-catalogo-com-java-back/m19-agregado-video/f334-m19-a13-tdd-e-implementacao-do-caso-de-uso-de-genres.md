---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado video"
aula: 13
titulo: "TDD e implementação do caso de uso de genres getAllById"
duracao: "05:37"
status: transcrita
conteudo_id: 12662
video_id: "60503381-416c-43fb-af83-b2da265a1c61"
temas: []
---

# TDD e implementação do caso de uso de genres getAllById

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado video](f334-m19-agregado-video.md)

← [TDD e implementação do caso de uso de categories getAllById](../m19-agregado-video/f334-m19-a12-tdd-e-implementacao-do-caso-de-uso-de-categories.md) · [Modificando input dos casos de uso getAllById para usar set](../m19-agregado-video/f334-m19-a14-modificando-input-dos-casos-de-uso-getallbyid.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. Bom, fizemos a categoria, fizemos a do Cast Member, agora vamos fazer o do gênero. O último caso de uso que vamos precisar para começar de vez a parte de expor o vídeo por GraphQL. Então bora lá. Vamos fazer a mesma coisa aqui, Cast Member o cast member category vou copiar o de categoria e vou colocar aqui no do gênero então beleza agora a gente só vai mudar Aqui na verdade é genre gateway.

**[00:46]** Vamos ver o list, como é que tá o output dele. Output, então vamos trazer esse mesmo output aqui. Cadê, cadê? Para este cara aqui beleza ahm, instance, ok aí aqui a gente vai receber um gênero e aí gênero ah, na na verdade vou até copiar aqui não vou nem me dar ao trabalho beleza e aqui ainda não temos esse método então a gente vai criar então findAll, a gente vai receber uma lista de string e vai retornar uma lista show de bola então já fizemos a implementação agora vamos partir para o teste vou copiar o do get aqui de categoria vou colocar aqui a gente vai focar nele. Então vou tirar isso aqui, tirar isso aqui, tirar esse cara aqui, beleza, e isso aqui que é de categoria vai embora, esse cara aqui é o gênero gateway aqui gênero e aqui é gênero gateway, aqui categorization gêneras, output, gênera

**[02:51]** gateway, beleza, e aqui gênera gateway, show de bola, vamos rodar os testes para garantir que eles estão passando, categorization gênero, gênero gateway e aqui gênero gateway. Beleza, então esse já foi. Agora vamos fazer a implementação, na verdade, do ElasticsearchGateway. Então deixa eu primeiro copiar aqui esse cara. Beleza, agora a gente vai lá pro Jana ElasticsearchGateway e vamos trazer aqui. Ele vai devolver uma lista de gênero gênero toGender. Beleza, isso aqui foi fácil. Agora a gente vai pro castMemberElasticGatewayTest Elastic Gateway Test e vamos trazer esses três testes aqui e agora Genre, Elastic Gateway, Test vamos lá pra baixo e vamos colar esses testezinhos e adequá-los então, ó, trouxe aqui vou copiar esses caras eu vou até arrumando esses aqui, ó Genre Gateway e Genra Gateway, né, são os testes infelizes, agora a gente vai ajustar Show de bola, vamos mudar todos os tags então.

**[04:32]** Opa, o genre tem um inmemory, então vamos implementar ele aqui. Basicamente, fazer as mesmas varidações aqui if == no isEmpty return lista vazia se não .stream.map dis.db.get 2.2.get.toList Show de bola! Então vamos rodar os testes aqui agora do nosso Elasticsearch, Genera Elasticsearch Gated Test e esperar passar tudo para garantir que a gente tenha nosso caso de uso e o método NeoRepositório 100% testado de maneira integrada. Então, passou como esperado.

---

← [TDD e implementação do caso de uso de categories getAllById](../m19-agregado-video/f334-m19-a12-tdd-e-implementacao-do-caso-de-uso-de-categories.md) · [Modificando input dos casos de uso getAllById para usar set](../m19-agregado-video/f334-m19-a14-modificando-input-dos-casos-de-uso-getallbyid.md) →
