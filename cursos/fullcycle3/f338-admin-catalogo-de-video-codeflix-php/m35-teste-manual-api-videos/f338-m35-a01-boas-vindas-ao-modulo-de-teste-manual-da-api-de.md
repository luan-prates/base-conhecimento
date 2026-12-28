---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Teste manual API videos"
aula: 1
titulo: "Boas-vindas ao módulo de teste manual da api de videos"
duracao: "01:16"
status: transcrita
conteudo_id: 9325
video_id: "6982dfe1-ee0f-49df-82f6-3d2ad233b23a"
temas: []
---

# Boas-vindas ao módulo de teste manual da api de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Teste manual API videos](f338-m35-teste-manual-api-videos.md)

← [Usar helpers para refatorar o método update do controlador do video](../m34-refactor-api-videos/f338-m34-a10-usar-helpers-para-refatorar-o-metodo-update-do.md) · [Testando manualmente a listagem da api de videos](../m35-teste-manual-api-videos/f338-m35-a02-testando-manualmente-a-listagem-da-api-de-videos.md) →

## Transcrição

**[00:00]** Agora, o que nós vamos fazer? A gente vai começar algo bem importante, onde nós vamos efetivamente testar a API de forma manual e vamos encontrar, para a nossa surpresa, um bug. Embora a gente tenha toda uma cobertura de testes, aqui entra um bugzinho, mas é um bug bem difícil de pegar até mesmo por teste. Por quê? Porque entra a questão de banco de dados. Como a gente rodou nossos testes no banco de dados SQLite, ele não tem uma restrição de tipos muito bem definida. Então, por exemplo, ele é uma coluna do tipo enum. Já no MySQL, que é o tipo de banco de dados que a gente vai efetivamente trabalhar, ou até mesmo Oracle, ou Postgres, eles são mais restritos a tipos. Então, esse erro a gente só consegue pegar nesse caso aqui, ou se eu tivesse dado o nosso teste justamente em um banco de dados MySQL, que faria bem lento, não faria muito sentido.

**[00:48]** Então, por isso que mesmo seguindo todo esse processo que a gente fez, pegar esse tipo de erro agora, a gente só pega em teste manual. Normalmente, salvo as exceções, só em teste manual. Então, vamos, a partir de agora, trabalhar com os nossos testes manuais para pegar eventuais bugs, verificar o comportamento da nossa API, status code, verificação da nossa cobertura de testes, realmente com o OK. Então é isso aí, e bora para a nossa aula.

---

← [Usar helpers para refatorar o método update do controlador do video](../m34-refactor-api-videos/f338-m34-a10-usar-helpers-para-refatorar-o-metodo-update-do.md) · [Testando manualmente a listagem da api de videos](../m35-teste-manual-api-videos/f338-m35-a02-testando-manualmente-a-listagem-da-api-de-videos.md) →
