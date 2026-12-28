---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase atualizar video encoded"
aula: 1
titulo: "Boas-vindas ao módulo de caso de uso de atualizar vídeo encoded"
duracao: "01:21"
status: transcrita
conteudo_id: 9442
video_id: "d51761e5-ee01-47e0-8cd6-ddec6983e2cc"
temas: []
---

# Boas-vindas ao módulo de caso de uso de atualizar vídeo encoded

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase atualizar video encoded](f338-m36-usecase-atualizar-video-encoded.md)

← [Testar manualmente a api de deletar videos](../m35-teste-manual-api-videos/f338-m35-a07-testar-manualmente-a-api-de-deletar-videos.md) · [Criar teste unitário do use case de atualizar video encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a02-criar-teste-unitario-do-use-case-de-atualizar.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos, sejam muito bem-vindas. Esse módulo aqui é bem interessante, por quê? Porque nele a gente vai criar algo agora que foge bastante do contexto de CRUD. Até então, no nosso projeto, a gente trabalhou bastante com o conceito de CRUD. Categorias, gêneros, cart-members, vídeos que também foi um CRUD. Mas, agora, neste módulo aqui em específico, a gente vai criar o nosso use case que representa a intenção real. É o seguinte, quando a gente cria um vídeo ali, e ele tem a mídia, no caso a mídia do vídeo, que é o vídeo do vídeo, ele pega esse vídeo, manda para o microencoder, o encoder vai lá, processa esse vídeo e devolve para a gente. Nesse momento, a gente precisou de um use case que vai representar essa intenção, vai pegar esse vídeo, o encoder, ou seja, o real encoder, e vai atualizar no nosso banco.

**[00:48]** Então, veja, ele tem um papel muito específico e é bom que agora foge bastante do conceito de CRUD. Então, é exatamente isso que a gente vai trabalhar a partir de agora. É um use case bem simples, a gente já tem um repositório funcionando bonitinho para atender ele, e agora a gente vai simplesmente fazer o teste unitário para ter todas as questões bem feitas, inclusive agora a gente tem alguns facetes bem interessantes no teste unitário com alguns conceitos a mais, e o nosso teste de integração para validar que está tudo ok. Então, é exatamente isso que a gente vai fazer a partir de agora. Então é isso aí, e bora para as nossas aulas.

---

← [Testar manualmente a api de deletar videos](../m35-teste-manual-api-videos/f338-m35-a07-testar-manualmente-a-api-de-deletar-videos.md) · [Criar teste unitário do use case de atualizar video encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a02-criar-teste-unitario-do-use-case-de-atualizar.md) →
