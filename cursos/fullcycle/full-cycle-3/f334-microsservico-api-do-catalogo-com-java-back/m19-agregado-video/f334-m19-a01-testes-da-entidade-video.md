---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado video"
aula: 1
titulo: "Testes da entidade video"
duracao: "08:07"
status: transcrita
conteudo_id: 12650
video_id: "d871136d-2b31-4635-9f10-5ac2dc13c026"
temas: []
---

# Testes da entidade video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado video](f334-m19-agregado-video.md)

← [Customizando messageconverter de json do restclient](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a04-customizando-messageconverter-de-json-do.md) · [Criando a entidade video](../m19-agregado-video/f334-m19-a02-criando-a-entidade-video.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos bem-vindos a mais uma aula e bem-vindos a mais um módulo. Então neste módulo vamos começar finalmente o último agregado que é o agregado de vídeo. E nele nós vamos persistir tudo, mas focado nesse módulo a gente só vai até os casos de uso. Depois a gente vai fazer os demais. Entãoora lá vamos começar pelos testes e o patrão lugar errado dentro de domencher se teste vamos que a pasta vinha nova aqui chamada vídeo e aqui nós vamos dar um out insert vídeo test e aí assim como de categoria não vou trazer o de gênero vou fazer uma cópia do de gênero given a value paramos vai call with an instantiate na verdade é o seguinte eu vou lá no admin vou lá no admin e vou pegar do domende lá os testes e a gente vai ajustar aqui o nosso, nós causa, given valid params, when calls new video should instantiate given valid video when calls update should o pedido não pegar esse primeiro depois a gente faz os demais então vamos lá é que tem e unite test e aí oi oi boa e aí vem velho de paramos um anúncio o if não é nem meu vídeo o efe instante e então expecta o title expecta de script

**[01:50]** a la onde é o ano o ano a gente não vai trabalhar com essa com essa construção aqui mas se bem que apesar apesar dela ser interessante em dias é a primeira a ser interessante trabalhar com ela assim do rei chão open pub raven vamos fazer aqui o enumerado de rei que vai fazer sentido a gente trazer ele então search main video cadê rating aqui tudo bem a gente ainda nem tem ele não precisamos trazer agora vamos trazer no próximo beleza a gente vai construir o rating no próximo. Categories. Categories unique, aqui tem uma diferença. A gente vai passar já o vídeo, trailer, banner, thumbnail e thumbnail off aqui pra ele então a gente vai passar estes links tá bom e aí é armazenar os links então expected video expected trailer deixa thumbnail expected thumbnail off e qualquer último expected expected banner e um só trailer

**[04:06]** banner thumb thumb half e vai ter um ultimo cara que é o seguinte expected link o link vai ser na verdade o link não faz sentido estar aqui, é isso mesmo a gente vai armazenar isso aqui direto. Vamos passar todos esses... control c, control v, segurando alt vou arrastar aqui para baixo, end e coma, virgula.

**[05:05]** Beleza, o resultado desse cara vai ser isso aqui, não nulo, todos esses get alguma coisa na verdade vai ser id o id vai ser equals que a gente está passando aqui pera aí, expected id id-utils.unique na verdade a gente até pode usar o id-utils.unique aqui também expected id aqui também é expect id, então expect id igual f ao vídeo ponto id, faltou as datas também, então created updated, created at, created at, updatedge, o vídeo a gente não tem ativo, cadê, ah tem o publisher na verdade, beleza, createdEdge, updatedEdge, que vai ser instantutils.now, beleza, .null beleza beleza, então assert equals pra esse cara, assert equals pra esse também e a gente vai ter que passar aqui também, então view title expected id, title description, created edge, expected updated at

**[06:47]** updated at, beleza isso aqui a gente não precisa expected title vai ser igual description launched at duration opened Launched at Duration Opened Published Rating Categories Genres Cast Members Vídeo Trailer Banner Thumb vídeo, trailer, banner, thumb, thumb e domain event não tem. E aí a gente não vai precisar, na verdade, waster does not throw não faz sentido aqui também.

**[07:42]** É isso aqui que a gente precisa, na verdade. O if e essas verificações aqui, garantindo que tudo vai dar o match com o que a gente tem aqui. Então, é isso. Na próxima aula a gente faz a implementação e depois também a gente começa a trazer testes para validações e a implementação da validação. Então, até breve.

---

← [Customizando messageconverter de json do restclient](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a04-customizando-messageconverter-de-json-do.md) · [Criando a entidade video](../m19-agregado-video/f334-m19-a02-criando-a-entidade-video.md) →
