---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - API"
aula: 1
titulo: "Sobre a integração de genre com Nest"
duracao: "01:38"
status: transcrita
conteudo_id: 11943
video_id: "3552ec51-16b8-4758-9440-f99965c34165"
temas: []
---

# Sobre a integração de genre com Nest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - API](f344-m18-genre-api.md)

← [Criando caso de uso de exclusão de gênero](../m17-genre-casos-de-uso/f344-m17-a10-criando-caso-de-uso-de-exclusao-de-genero.md) · [Injection scopes do Nest](../m18-genre-api/f344-m18-a02-injection-scopes-do-nest.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Continuando a nossa saga aqui no nosso CodeFix, ou seja, diminuindo o catálogo, nós vamos partir agora para a API de gênero. E diferente de Cast Member e de categoria, nós vamos ter algumas coisas novas ali para poder fazer a integração com o Nest, como o Event of Work, e o modo que a gente registrar ele vai fazer uma total diferença no trabalho ao decorrer das requests que são recebidas. Então, vamos aqui para o VS Code. Nesta aula, eu não quero abordar nenhum assunto específico, eu só quero mostrar exatamente que se muitas coisas são iguais, eu não vou implementar do zero. Então, a gente vai repassar nas próximas aulas todos esses arquivos.

**[00:46]** Então, tem mudança ali no módulo principal, vai ter uma mudança no módulo de categoria, nos provedores, que também tem aquele validador lá, que nós criamos lá das categorias, tem o registro do Event of Work, está vendo? Então, é bom que fica aí no controle de versão para vocês, mas basicamente a questão é criar as coisas dos gêneros, como o Controller, Providers, os Testes, os DTOs, e a Feature ali para os testes. Então, eu queria passar essa aula para deixar claro o que eu vou passar daqui para frente. Então, eu estou me concentrando exatamente no que é novo e também toda a aula vai sendo segmentada com um guia de para vocês.

**[01:34]** Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando caso de uso de exclusão de gênero](../m17-genre-casos-de-uso/f344-m17-a10-criando-caso-de-uso-de-exclusao-de-genero.md) · [Injection scopes do Nest](../m18-genre-api/f344-m18-a02-injection-scopes-do-nest.md) →
