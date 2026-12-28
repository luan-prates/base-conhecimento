---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 3
titulo: "Atualização do Schema no projeto de testes e2e"
duracao: "01:52"
status: transcrita
conteudo_id: 12741
video_id: "fddaf2d5-a87f-41d9-888e-9310f5abc4c7"
temas: []
---

# Atualização do Schema no projeto de testes e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Definição do Schema](../m20-api-graphql-video/f337-m20-a02-definicao-do-schema.md) · [Criação das Test Fixtures](../m20-api-graphql-video/f337-m20-a04-criacao-das-test-fixtures.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora pra que a gente consiga trabalhar nos nossos testes em ShowEngine, nós precisamos primeiro atualizar o nosso schema. Então, relembrando, nós temos aqui um arquivo chamado schema.graphQL, onde nós temos todas as queries, todos os types que nós expomos lá na nossa API. Nós precisamos disso, porque nós estamos utilizando aqui um package específico chamado Strawberry Shake, que ele lê esse esquema e ele permite que a gente crie operações baseado nesse esquema. E nós mantemos aqui, claro, a nossa query de vídeos, que nós adicionamos na aula anterior. Por isso, nós vamos colocar essa aplicação pra rodar. Então, eu vou executar ela aqui. Vamos esperar aqui que ela seja executada com sucesso.

**[00:46]** Beleza, já tem o container rodando com a nossa aplicação. Agora eu vou até o terminal, eu vou abrir aqui o terminal na pasta de testes em ShowEngine. E aqui eu vou executar .NET GraphQL Update. Beleza, e agora ele já baixou aqui o novo schema. E se nós observarmos as alterações, nós teremos aqui um novo campo adicionado, o campo de vídeos dentro do nosso type query, com todos os parâmetros que nós especificamos. Temos aqui o nosso novo payload, vídeo-payload, search-video-payload e temos inclusive o nosso enum de rating, se nós observarmos aqui. Temos também aquelas classes adicionais que nós criamos pra representar os relacionamentos. Dessa forma agora nós conseguimos criar as queries pra nós testarmos. No nosso caso nós fizemos uma única query, então nós vamos definir esse arquivo GraphQL com essa operação na nossa próxima aula, porque agora o nosso esquema já está atualizado.

**[01:48]** Espero que você tenha gostado e nós nos vemos na nossa próxima aula.

---

← [Definição do Schema](../m20-api-graphql-video/f337-m20-a02-definicao-do-schema.md) · [Criação das Test Fixtures](../m20-api-graphql-video/f337-m20-a04-criacao-das-test-fixtures.md) →
