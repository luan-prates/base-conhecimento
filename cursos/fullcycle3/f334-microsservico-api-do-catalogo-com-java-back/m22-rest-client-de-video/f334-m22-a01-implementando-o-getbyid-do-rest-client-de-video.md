---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Rest client de video"
aula: 1
titulo: "Implementando o getbyid do rest client de video"
duracao: "08:16"
status: transcrita
conteudo_id: 12681
video_id: "222f557e-5abf-4413-925f-8242bc165303"
temas: []
---

# Implementando o getbyid do rest client de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Rest client de video](f334-m22-rest-client-de-video.md)

← [Aplicando padrão builder para construção de query dinâmica](../m21-gateway-de-video/f334-m21-a09-aplicando-padrao-builder-para-construcao-de-query.md) · [Testes integrados do getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a02-testes-integrados-do-getbyid-do-rest-client-de.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula e bem vindos a mais um módulo. Então fizemos aqui já o domínio agregado de vídeo, a API GraphQL de vídeo e a persistência. Agora está faltando as últimas duas partes que é o CDC, o Change Data Capture de vídeo, então houve alguma mudança lá no vídeo, a gente ser trigado, ser sensibilizado e fazer o get do vídeo para refletir na nossa base e essa parte também que eu comentei que é o do get, o do client externo, que é o que a gente vai trabalhar agora. Então, bora lá, vamos começar aqui com os testes. Então, na verdade, a gente vai criar um, dentro aqui de vídeo, para gênero, a gente criou o genre Gateway aqui.

**[00:50]** E aqui no category, também fizemos o category Gateway. Só que esses nomes estão muito confusos. Então, eu já vou aproveitar para renomear para a janra Client, porque ele é o Client de acesso a um sistema externo. Apesar de ter o Pattern Gateway descrito no livro PPO, que é Patterns of Enterprise Application Architectures, tem o Pattern Gateway lá, mas também temos o padrão Client que é um padrão de nomenclatura ou seja, para todos os clientes de acesso a um sistema externo que também funciona bem até poderia ser Client Gateway aqui talvez, não sei se fica demais enfim, mas vamos deixar não tá tudo bem acho que pode ter mistura demais vamos deixar como client não tem problema rename to filter test genre listener genre client GenreListener, GenreClient, o Parameter GenreClient e aqui também vai ser GenreClient.

**[02:11]** E aí aqui vai ser GenreRestClient. client, e aí vamos renomear aqui tudo para client, vamos renomear aqui para client, e beleza, estava muito meio ruim, assim fica menos ambíguo. Beleza, então agora o que a gente vai fazer? A gente vai criar aqui basicamente o vídeo, a gente pode fazer aqui, vou copiar do gênero aqui e vou renomear para vídeo, aqui a gente tem o vídeo gente tem o vídeo não temos ainda o vídeo do dto então a gente vai ter e aqui é vídeo off id beleza e aqui basicamente a gente vai criar um record class vídeo dto e aqui a gente vai conseguir utilizar esse cara, beleza. O vídeo DTO é basicamente isso aqui tudo Duration, Opened, Published, Video, Trailer, Banner, Thumbnail, Thumbnail Off, Categories IDs, Cast Members IDs, Gêneros e Created That.

**[03:54]** E aí por fim a gente vai criar, deixa eu até copiar o do gênero aqui, vamos criar o nosso Video REST Client. Cache. Vamos lá, vamos configurar o nosso cache. Então, onde tem admin genres, aqui a gente vai mudar para vídeos, só que aqui a gente precisa adicionar aqui também. Então, admin vídeos, beleza, deixa eu ver se tem mais algum lugar só no teste tá então admin vídeos vídeos namespace vídeos rest client get credentions e aqui a gente vai ter que criar um pra vídeos também opa criar um pra vídeos vídeos e aqui a gente vai usar o do vídeos beleza então temos o rest client do vídeo e temos o get credentials que esse cara é compartilhado ele implementa o vídeo client e o vídeo client ele E o VideoClient retorna um VideoDto, e aqui chama VideoOfId, e aqui também é VideoId.

**[05:17]** Show de bola, e aqui é VideoDto também. Então, já temos quase a nossa implementação aqui. A gente precisa, na verdade, agora é fazer outras configurações que a gente tem. Então, por exemplo, aqui no REST, vamos configurar o REST Client. Cadê? Configurations, Security, REST Client. Aqui a gente vai ter um cara novo né então deixa eu até colocar aqui em cima ele vai ser o videos e aqui é arroba videos e aqui é videos REST client properties e agora a gente vai ter aqui o nosso configuração de REST Client, vídeos, vídeos, vídeo HTTP Client passando o ObjectMapper corretamente e aí é isso e agora a gente tem que ir lá no properties e configurar aqui, vamos buscar aqui no properties, genres, então tem no end to end test, application e no integration, beleza, então vamos lá, application aqui, cá fica rest client, duplicar essa linha e vídeos e aqui é vídeos, beleza, precisa de mais aqui?

**[07:09]** Precisa, APIs diferentes, você pode ter configuração um pra cada um. Como aqui vai ser o mesmo serviço, vou deixar aplicado a mesma configuração no development não tem nada production não tem nada sandbox não tem nada e aqui tem então aqui no teste no configuração de timeout e aqui nada só sobrescrevendo realmente esse cara. Aqui não tem nada. Beleza, então acho que é isso.

**[07:57]** Fizemos basicamente toda a implementação do nosso REST Client. Olha como foi fácil, basicamente copiando e colando o que tem. E substituindo algumas coisas para o contexto do vídeo. Mas não tem muito segredo. É isso mesmo. Bem prático. Vejo vocês na próxima aula.

---

← [Aplicando padrão builder para construção de query dinâmica](../m21-gateway-de-video/f334-m21-a09-aplicando-padrao-builder-para-construcao-de-query.md) · [Testes integrados do getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a02-testes-integrados-do-getbyid-do-rest-client-de.md) →
