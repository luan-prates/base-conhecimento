---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 3
titulo: "Criando a implementação do gateway de video"
duracao: "01:40"
status: transcrita
conteudo_id: 12674
video_id: "ac9fac45-47a9-4928-b213-adfe3a88fdae"
temas: []
---

# Criando a implementação do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [Criando o elasticsearch repository de video](../m21-gateway-de-video/f334-m21-a02-criando-o-elasticsearch-repository-de-video.md) · [TDD e implementação do método save do gateway de video](../m21-gateway-de-video/f334-m21-a04-tdd-e-implementacao-do-metodo-save-do-gateway-de.md) →

## Transcrição

**[00:00]** Bom, com o repositório pronto, agora a gente pode criar de fato a implementação do Gateway. Então vamos lá, outInsert, nova classe, VideoElasticSearchGateway, implement VideoGateway. Vamos trazer todos os métodos aqui. E a gente sabe que a gente vai precisar de Private Final Video Repository e vamos precisar também do Search Operations que já trabalhamos bastante com eles nos outros gateways. Então, final, final, e aqui a gente pode objects.requires no null.

**[00:56]** E aí a gente vai colocar aqui, arroba component, arroba profile, not development. Development. not development development development então o nosso está pronto e a gente precisa colocar o profile development no in memory porque nele a gente só vai usar quando está como profile development e esse aqui qualquer um que não seja development. Beleza, então nosso gateway já está pronto, o repositório já está pronto, a gente vai começar já a fazer as implementações e os TDDs e os métodos de cada carinha aqui.

---

← [Criando o elasticsearch repository de video](../m21-gateway-de-video/f334-m21-a02-criando-o-elasticsearch-repository-de-video.md) · [TDD e implementação do método save do gateway de video](../m21-gateway-de-video/f334-m21-a04-tdd-e-implementacao-do-metodo-save-do-gateway-de.md) →
