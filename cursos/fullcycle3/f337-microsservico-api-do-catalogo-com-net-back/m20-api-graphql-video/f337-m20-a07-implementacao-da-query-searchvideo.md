---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 7
titulo: "Implementação da query SearchVideo"
duracao: "01:47"
status: transcrita
conteudo_id: 12745
video_id: "30db8c4c-58e0-4945-8a92-d3a37fad4b40"
temas: []
---

# Implementação da query SearchVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Testes e2e da query SearchVideo](../m20-api-graphql-video/f337-m20-a06-testes-e2e-da-query-searchvideo.md) · [Sobre carregamento de dados sob demanda em GraphQL](../m20-api-graphql-video/f337-m20-a08-sobre-carregamento-de-dados-sob-demanda-em-graphql.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Nessa aula nós iremos implementar a nossa query. Já estou aqui com o projeto de API Adapter aberto, nós iremos abrir aqui a classe VideoQueries, onde nós temos o método getVideosAsync. E aqui nós teremos uma implementação muito simples, tá? Em primeiro lugar, nós precisamos criar o input que nós iremos enviar para o nosso useCase. Então, nós vamos aqui declarar o input como sendo um newSearchVideoInput, passando todos os parâmetros que nós estamos recebendo aqui, o page, per-page, search, o sort e o direction. E agora com esse input nós podemos de fato chamar o nosso useCase utilizando o mediator que nós já declaramos aqui, nós estamos recebendo a partir do nosso service provider. Então, nós vamos chamar aqui mediator.send, passando o input, repassando o cancelationToken, onde nós receberemos o output. E agora basta nós transformarmos esse output no searchVideoUpload, e isso não tem segredo, até porque nós criamos um método que faz esse mapeamento, que é o método fromSearchListOutput.

**[01:03]** Vamos colocar aqui um ponto e vírgula, e nós já temos aqui agora a nossa query disponível. Vamos verificar se tudo está funcionando, executando os testes que nós criamos na aula anterior. Então, eu vou vir aqui até testes em range, até GraphQL, vídeo, searchVideo, searchVideotest, e vou executar todos os nossos cenários. Claro que eu já estou com os containers rodando, então garanto que os containers aí estejam rodando na sua máquina também, para que a gente verifique se os testes vão passar ou não. O projeto está sendo compilado, provavelmente a aplicação está subindo, e agora aqui nós temos todos os testes executados com sucesso. Foram 11 cenários de testes, e todos eles passaram. Bom, espero que você tenha gostado. Vejo você na nossa próxima aula.

---

← [Testes e2e da query SearchVideo](../m20-api-graphql-video/f337-m20-a06-testes-e2e-da-query-searchvideo.md) · [Sobre carregamento de dados sob demanda em GraphQL](../m20-api-graphql-video/f337-m20-a08-sobre-carregamento-de-dados-sob-demanda-em-graphql.md) →
