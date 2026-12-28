---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 15
titulo: "Teste 2e2 e implementar o store da api"
duracao: "12:36"
status: parcial
conteudo_id: 9158
video_id: "3ce659ba-9cd4-4071-a2c9-52ade19d9e94"
temas: []
---

# Teste 2e2 e implementar o store da api

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste 2e2 api show not found](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a14-teste-2e2-api-show-not-found.md) · [Teste 2e2 store validar estrutura](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a16-teste-2e2-store-validar-estrutura.md) →

## Transcrição

> A legenda da plataforma termina em 07:43 de 12:36. O restante está pendente.

**[00:00]** Agora então a gente vai fazer um dos mais legais, que é justamente fazer o nosso teste end-to-end onde nós vamos cadastrar o novo vídeo. Lembrando que a gente vai fazer esse processo em várias etapas, eu vou começar então fazendo um cadastro bem simples, simplesmente a gente vai lidar, configurar o response etc. E depois a gente vai aprimorando isso. Então eu vou criar aqui o nosso novo teste, primeiro a gente vai começar pelo teste, então, eu vou prestar o evento de store, vou comentar aqui que é um teste. Vou testar o teste store, qual que é o endpoint aqui, eu pego aqui o response, post.json, pego o nosso endpoint, o endpoint é esse daqui mesmo, e o segundo parâmetro do nosso post.json é o nosso payload.

**[01:01]** Aqui no payload, deixa eu desabilitar esse copaio, acho que está mais aparente que ajudado. Vou criar aqui o nosso data, que são os dados que eu vou passar para cá com as informações básicas para me cadastrar um vídeo, por enquanto eu não vou validar, vou simplesmente mandar os dados válidos, depois a gente vai testar a validação também, aqui de payload, de data, tanto faz, quais são as informações básicas para a gente cadastrar um vídeo.

**[01:53]** Então, nós temos que passar um título, vamos passar a description, e mais, que são as informações obrigatórias, eu só abri aqui o nosso user case, só para a gente ver o que realmente precisa, resource, user case, video, temos o nosso create, editor, cadê o nosso editor de entrada, esse daqui, essas aqui são as informações obrigatórias, essas aqui, só para a gente ter como referência, vamos subir o nosso teste e vamos colocar essas informações obrigatórias, eu coloquei o título, eu coloquei a description, colocaram we are launched, we are launched, nome de lançamento foi 2000, duration, rating, livre, agora estou passando valores válidos, rating, agora tenho que passar as categorias, genres

**[03:52]** e os cast members, valores vazios, são informações obrigatórias, depois a gente pode criar packages para criar esses valores, passar os valores reais, enfim, logo, esse response então é isso que eu espero, beleza, vou rodar para espalhar, a gente nem tem a 7.1 criada, espalhou, o metastore não existe, vamos criar o nosso metastore, aqui no store eu vou injetar o nosso use case, vamos injetar aqui o nosso use case de criação, que é aquele nosso page, vídeo, use case, cuidado para não injetar o teste, e eu vou injetar também o nosso request, lembrando que vamos injetar o request, depois a gente injeta o validator, beleza, agora a gente vai fazer as validações no próprio domínio, agora o que é que eu vou fazer, o nosso use case, vamos chamar o metaseq, aqui no metaseq eu vou passar o nosso meu, e que ele espera aqui na entrada, no metaseq, e esse did you de

**[05:32]** entrada, e agora a gente passa as informações, o que é que eu preciso passar para ele aqui, como é que eu vou completar, agora o que eu pareço a fazer falta, eu preciso passar título, title, eu preciso passar transparente description, eu passo request description, próximo é o year-round, request year-round, próximo duration, open it, o que é que eu vou fazer, eu vou passar o meu, o meu, o meu, o meu, o meu, o meu,

**[07:14]** o meu, o meu, o meu, o meu, o meu, o meu, o meu, o meu, o meu, o meu, o meu, o meu,

---

← [Teste 2e2 api show not found](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a14-teste-2e2-api-show-not-found.md) · [Teste 2e2 store validar estrutura](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a16-teste-2e2-store-validar-estrutura.md) →
