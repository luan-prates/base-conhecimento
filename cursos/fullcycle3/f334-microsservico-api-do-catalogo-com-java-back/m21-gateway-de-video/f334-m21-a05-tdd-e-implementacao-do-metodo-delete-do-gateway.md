---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 5
titulo: "TDD e implementação do método delete do gateway de video"
duracao: "03:06"
status: transcrita
conteudo_id: 12676
video_id: "f0d13f6d-121f-4803-a291-50ace0620fc9"
temas: []
---

# TDD e implementação do método delete do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [TDD e implementação do método save do gateway de video](../m21-gateway-de-video/f334-m21-a04-tdd-e-implementacao-do-metodo-save-do-gateway-de.md) · [TDD e implementação do método findById do gateway de video](../m21-gateway-de-video/f334-m21-a06-tdd-e-implementacao-do-metodo-findbyid-do-gateway.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula e bom na aula de hoje a gente vai fazer o TDD e a implementação do delete by id de vídeo né então deixa eu fechar tudo aqui temos o na verdade eu não vou nem fechar vou abrir aqui nos testes do vídeo mesmo e vou no delete e vou até copiar esses caras aqui given invalid given given valid e given se bem que eu acho que não vai gerar tanto valor, eu vou pegar lá o do gênero mesmo.

**[00:47]** Então, gênero, gênero Elasticsearch, aqui, given invalid id e given invalid id. Beleza, é desse cara mesmo que eu vou pegar. Agora vamos lá pro vídeo e vamos colocar aqui embaixo. Então, given invalid id, when caused, it is based to deleted. Então, aqui, vamos persistir um vídeo, Java 21, Java 21, vídeo document, vídeo repository. Então, persistimos aqui esse cara. Vídeo repository, vídeo gateway. esse cara, video repository, video gateway, beleza então existesbyid, delete, existesbyid igual a false, e aqui video gateway passando um valor inválido e a gente já pode até vir aqui ó if videoid igual a null ou videoid.sblank return do contrário diz .videorepository deleteById Então aqui a gente está buscando um inválido, given null string, e a gente até pode vamos criar um outro test

**[02:30]** aqui given empty empty id então assim beleza todos eles deveriam simplesmente não lançar exceptions. E esse aqui deveria excluir de fato o vídeo. Esperando aqui passar lá... Show de bola, então todos passaram corretamente.

---

← [TDD e implementação do método save do gateway de video](../m21-gateway-de-video/f334-m21-a04-tdd-e-implementacao-do-metodo-save-do-gateway-de.md) · [TDD e implementação do método findById do gateway de video](../m21-gateway-de-video/f334-m21-a06-tdd-e-implementacao-do-metodo-findbyid-do-gateway.md) →
