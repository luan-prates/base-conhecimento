---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 51
titulo: "Implementando a limpeza do storage de videos no use case CreateVideo"
duracao: "02:09"
status: transcrita
conteudo_id: 10081
video_id: "4ed3bcba-3b92-4470-b7ff-e22f260c4319"
temas: []
---

# Implementando a limpeza do storage de videos no use case CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Escrevendo o teste para a limpeza no storage referente aos videos](../m16-videos-use-cases/f336-m16-a50-escrevendo-o-teste-para-a-limpeza-no-storage.md) · [Setup para os testes do use case GetVideo](../m16-videos-use-cases/f336-m16-a52-setup-para-os-testes-do-use-case-getvideo.md) →

## Transcrição

**[00:00]** Opa! Pá, pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E, bom, na última aula a gente escreveu o teste aqui do rollback nos casos de upload, né? Se der erro lá no commit, o upload tem que fazer rollback. Esse teste não tá passando, né? Conforme esperado. Então, bora lá pra implementar isso, cara. Vou só pegar aqui o nosso use case, né? E, bom, a gente já tem aqui o nosso uploadVideomedia. Ele faz o upload. E aí, se der algo ruim, a gente já sabe o que vai cair aqui. ClearStorage. A gente pode usar esse mesmo cara. E a gente pode seguir da mesma maneira esses dois carinhas aqui. Se o video.media for diferente de NULL, a gente sabe que ele trouxe um video.media, né?

**[00:46]** Então, a gente vai lá e manda o video.media.path, né? FilePath, na verdade. Aqui pro delete do nosso storage. E a mesma coisa quanto ao trailer. Trailer, storage, né? Delete aqui. Video.trailer.path. E, na verdade, filePath. E, boa. Em tese, é isso. Vamos fazer o teste? Vamos pegar aqui o nosso teste que tava quebrando. Chamar ele agora. Vamos ver. Belezinha, tá passando.

**[01:31]** Bom, é isso, né? Caso tenha vindo uma mídia, ele vai lá e vai limpar o storage. Caso tenha vindo um trailer, tenha vindo não, né? Tenha vindo e tenha salvo. Ele tem atualizado aqui, né? Se só vier e der algum erro e, enfim, não tiver salvo, ele nem vai chamar, né? Porque vai estar NULL esse cara. Mas caso a nossa agregação já esteja ali com a mídia, até porque subiu e atualizou no agregado ali, na entidade, a gente vai lá e apaga. Mesma coisa pro trailer. Se tiver, a gente vai lá e apaga. Ok? Bom, essa aula era isso mesmo. Era só trazer aí como que a gente ia limpar, né? E, na próxima aula, a gente parte ali pro próximo use case, que vai ser o GetVideo, beleza? Obrigado por estar comigo em mais uma aula e até a próxima. Valeu, abraço!

---

← [Escrevendo o teste para a limpeza no storage referente aos videos](../m16-videos-use-cases/f336-m16-a50-escrevendo-o-teste-para-a-limpeza-no-storage.md) · [Setup para os testes do use case GetVideo](../m16-videos-use-cases/f336-m16-a52-setup-para-os-testes-do-use-case-getvideo.md) →
