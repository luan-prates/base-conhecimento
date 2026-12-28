---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase atualizar video encoded"
aula: 7
titulo: "Fazer cast nos enums do model de video"
duracao: "02:01"
status: transcrita
conteudo_id: 9448
video_id: "e7239a8b-e65b-4304-9ea1-75a9d6e9c994"
temas: []
---

# Fazer cast nos enums do model de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase atualizar video encoded](f338-m36-usecase-atualizar-video-encoded.md)

← [Teste de integração atualização da media do vídeo no banco](../m36-usecase-atualizar-video-encoded/f338-m36-a06-teste-de-integracao-atualizacao-da-media-do-video.md) · [Boas-vindas ao módulo de rabbitmq](../m37-rabbitmq/f338-m37-a01-boas-vindas-ao-modulo-de-rabbitmq.md) →

## Transcrição

**[00:00]** o que eu vou fazer agora, o que nós vamos fazer agora, eu vou corrigir um bug mas é um bug relacionado a parte de banco, então logo é um bug diretamente nessa camada de infra, então o que a gente vai fazer, é que esse bug deixa eu ver aqui, de app, de models, pegar aqui o nosso model vídeo e aqui em vídeo, o que a gente tem, nós temos todos os relacionamentos com mídia, com trailer, com banner, com thumb, thumb health, e assim por diante e a gente utilizou enums, então nesses enums aqui, nosso media está, nosso media types etc, veja que a gente utilizou o enum, e eu marquei esse enum com o tipo inteiro no banco de dados MySQL, esses erros aqui, a gente não consegue pegar no nosso teste porque a gente está utilizando, no caso, um banco SQLite, não dá pra pegar agora num banco que tem uma restrição maior, no caso MySQL, em um banco Oracle, coisa do tipo então esse erro acaba estourando, e como eu já sei que esse erro vai estourar pra gente o que eu poderia fazer, como nesse nosso caso aqui, o enum, ele está na nossa camada de infra eu podia vir aqui e mudar pra string, e rodar os testes de novo, rodar os migrations de novo e está tudo ok, estaria certo, é uma opção outra alternativa, eu simplesmente vim aqui fazer o casting exatamente como a gente fez em módulos passados, lá no nosso repositório, lembra?

**[01:24]** no nosso repositório quando a gente inseria as medias, etc, a gente fez o casting vou fazer o mesmo aqui também, fica fácil também podia fazer o casting também atrás do próprio módulo, dá certo também porque o Laravel tem recurso pra isso então eu vou fazer isso daqui, embora agora não vai parecer nada demais mas vai por mim que isso daqui depois, pra gente descobrir o que estava dando erro quando trabalhar com os micro-CVs, pra gente conseguir identificar o erro isso daqui ia dar um trabalho gigantesco então, me agradeça que eu já adiantei a tua vida é isso aí, e bora pra próxima aula

---

← [Teste de integração atualização da media do vídeo no banco](../m36-usecase-atualizar-video-encoded/f338-m36-a06-teste-de-integracao-atualizacao-da-media-do-video.md) · [Boas-vindas ao módulo de rabbitmq](../m37-rabbitmq/f338-m37-a01-boas-vindas-ao-modulo-de-rabbitmq.md) →
