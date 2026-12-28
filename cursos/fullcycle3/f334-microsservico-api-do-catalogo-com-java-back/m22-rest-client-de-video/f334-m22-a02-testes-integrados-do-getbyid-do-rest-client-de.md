---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Rest client de video"
aula: 2
titulo: "Testes integrados do getbyid do rest client de video"
duracao: "11:24"
status: transcrita
conteudo_id: 12682
video_id: "a4acf553-a827-4b64-af4d-63da3abc7a61"
temas: []
---

# Testes integrados do getbyid do rest client de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Rest client de video](f334-m22-rest-client-de-video.md)

← [Implementando o getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a01-implementando-o-getbyid-do-rest-client-de-video.md) · [Criando o kafka listener de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a01-criando-o-kafka-listener-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. Na aula passada a gente fez a implementação do REST Client do vídeo e também fizemos o refactor de mudar tudo que estava como Client, como Gateway, sendo o pattern de acesso externo. A gente mudou para Client e também aqui REST Client para não ficar muito confuso e agora a gente vai fazer o teste né então vamos lá no do gênero e o abriu errado gênero REST Gateway eu vou trazer aqui vídeo REST Gateway test REST Gateway não né é como REST client test e aqui o do gênero não mudou estranho que eu selecionei para mudar o resto cliente teste eo de categoria também mudou o resto cliente testes beleza já decolheu os três. Aqui a gente vai injetar o video-rest-client e o credentials também vai ser o mesmo, não vamos precisar mudar.

**[01:12]** Aqui no abstrato a gente tem algumas configurações extras, então aqui a gente tem que trazer o video. Ele fica lá no video-rest-client... mentira, pera aí, vídeo tá aqui ó, a gente tem meio que uma cópia, então o vídeo, video rest client ponto namespace, beleza, só para ele resetar, para ele fazer as paranauê, então aqui já foi agora aqui, given a vídeo when received 200 from server should return ok, então vídeos golang vídeo dto e aqui tem uma penca de coisa, né então vamos lá, deixa eu só renomear aqui tudo que era tech para goleng access e aqui ó vídeos vídeo off-id goleng e aqui tudo isso aqui é vídeos, só que agora isso tudo aqui, acho que a gente pode pegar lá do vídeo document para facilitar, e aí a gente vai em golang e aqui passar o vídeo o vídeo dto ele recebe o recebe tudo como string né então o duration

**[02:56]** acho que o duration ta invertido launchedjet rating então duration ta invertido é vídeo banner está invertido. Video, banner, created-ad, updated-ad, está lá embaixo. E aí é categories, cast members, categorias, cast members, gêneros. Beleza. Então, o primeiro já corrigimos parcialmente, então agora falta as verificações, a gente pode pegar lá no Video Elasticsearch Gateway Test, que aqui com certeza vai ter todas as verificações que a gente precisa. traz pra cá basicamente todos esses expect na verdade é é que o vídeo e todos esses caras aqui deixa até fazer um Vou deixar assim. Então, createdAt.

**[04:08]** createdAt toString. O updatedAt. Isso aqui é launched, duration, openedategories Ids, Gênera Ids, Gêneras, Cast Members, vídeo, trailer, banner, thumbnail e thumbnail off.

**[05:12]** E aqui é basicamente o link também. Então, beleza, o primeiro já foi. Vamos aqui para o próximo. Given a valid video, when received two calls, should return cached value. Então, deixa eu trazer isso aqui. A gente vai precisar. Videos. Golang. Video of ID. Golang. Video of ID. Golang. vídeo of id golang vídeo of id golang beleza e aí deixa eu trazer os milhares de assertions aqui aparentemente a gente também usa actual video golang no cache de videos, Actual video, 500, message internal, videos, video of ID e videos aqui, garantindo que teve dois retries.

**[06:40]** Então, essa aqui até pode ser interessante. Expected retries final var aqui em cima beleza given a video when receive 404 months found, should return empty. Então, expected retries, na verdade, é 1. 1. Video of ID. E aqui é videos. Given a video, when received timeout, should return error. Então, timeout observed from videos aqui a gente vai ter o aqui a gente pode trazer esse carinha aqui também então beleza então beleza vídeos vídeos aqui é goleng goleng goleng e vídeo off-id e aqui é basicamente o expected hit price vai no var atai esse cara tem que ser aqui em baixo é bolling aí de

**[08:23]** próximo given a video when book has this full should return error então book has the videos video video of id when given call when cb is open should return error aqui é video aqui é video aqui vai ser videos video Qual when CB is open should return error? Aqui é vídeo. Aqui é vídeo. Aqui vai ser vídeos. Vídeo. E aqui é vídeos. Beleza. E aqui a gente até poderia colocar também. Expected ID. E aqui. O que a gente colocou? aqui ó 1, 2, 3 beleza, given server error when is more than threshold should open cb então, videos videos, vai retornar 500, internal error video of id, depois video of id de novo e vídeos aqui embaixo.

**[09:36]** E é isso, vou mudar todos os testes então. verificando tudo teste desde sucesso até erro ao bookhead ao circuit breaker ao sitfice e alguma coisa quebrou vamos ver o que está quebrando aqui no suchbin aquele querido que eu sempre esqueço que está faltando criar um teste pra ele aqui ó o mock do vídeo repository vídeo repository boa agora vai já passa a passar de prima né?

**[10:30]** Fechar esse cara, fechar esse cara, beleza Opa, só um falhou Given error when When is more than threshold should open circuit breaker Expected open actually closed Ele é bem o último teste. Vídeos. Ah, falta mudar isso aqui. Vídeo. Boa, vamos de novo show de bola então temos o nosso REST Client 100% testado espero que vocês tenham gostado vejo vocês na próxima aula

---

← [Implementando o getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a01-implementando-o-getbyid-do-rest-client-de-video.md) · [Criando o kafka listener de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a01-criando-o-kafka-listener-de-video.md) →
