---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 16
titulo: "Atualizar a thumb do video"
duracao: "02:51"
status: transcrita
conteudo_id: 8922
video_id: "8b0bec72-48b9-4b97-a1db-7e9bfcda4b43"
temas: []
---

# Atualizar a thumb do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Teste de integração atualizar a thumb do video](../m29-medias-do-video/f338-m29-a15-teste-de-integracao-atualizar-a-thumb-do-video.md) · [Teste de integração atualizar a thumb half do video](../m29-medias-do-video/f338-m29-a17-teste-de-integracao-atualizar-a-thumb-half-do.md) →

## Transcrição

**[00:00]** Na última aula a gente não fez o nosso teste, o teste tá falhando, assim como tem que ser, que é justamente o teste que vai atualizar a imagem do vídeo, no caso Thumb. Acredito que o teste deu tudo certo e agora vamos fazer a implementação. Vamos ver aqui no nosso vídeo Trait e vamos implementar isso. Vou copiar aqui do nosso UpdateImageBanner. Vou chamar ele de UpdateImageThumb. Opa, Thumb. Opa, vai ficar mais atrapalhando que ajudando aqui. Vamos atualizar o Thumb, onde recebe a entidade e ok. Essa variação aqui de banner, eu vou chamar ela de ImageThumb ou simplesmente Thumb, mas Thumb.

**[00:59]** Aqui do nosso Entidade eu pego a Thumb, ThumbFile. O nome do relacionamento no Model, sempre importante de estar conferida. Vou abrir o nosso Model de vídeo. É Thumb. Muito cuidado com esses dados aqui, porque às vezes tem um detalhezinho bem pequenininho, que você passa e usa aqui, que é difícil às vezes pegar. E o tipo que vai inserir no banco, muito importante, é um tipo Thumb. Ok. O nome do relacionamento é Thumb e não Banner. Está feito. Agora eu venho aqui no repositório, no nosso UpdateMedia. E agora vou só dar um espacinho aqui e vamos atualizar.

**[01:48]** Opa. Vamos atualizar agora o Thumb. ImageThumb. Só isso e nada mais. Vamos só dar esse teste aqui. Falhou. Por que está retornando O? Realmente, por que está retornando O? Porque faltou aqui o nosso ConvertObject. Converte o objeto do Model para a entidade. Faltou justamente setar, no caso, a Thumb. Vamos setar agora. SetThumb. Deixa eu mudar essa variável aqui para Banner. Mudar ela para Thumb. Vou ver se não esqueci nada.

**[02:37]** Perfeito. Modo aqui de novo. Passou. Modo topo teste do arquivo e... Passou também. É isso aí e bora para a nossa próxima aula.

---

← [Teste de integração atualizar a thumb do video](../m29-medias-do-video/f338-m29-a15-teste-de-integracao-atualizar-a-thumb-do-video.md) · [Teste de integração atualizar a thumb half do video](../m29-medias-do-video/f338-m29-a17-teste-de-integracao-atualizar-a-thumb-half-do.md) →
