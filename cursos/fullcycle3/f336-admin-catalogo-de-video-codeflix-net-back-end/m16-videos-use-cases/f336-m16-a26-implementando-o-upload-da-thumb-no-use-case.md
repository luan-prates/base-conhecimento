---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 26
titulo: "Implementando o upload da thumb no use case CreateVideo Parte II"
duracao: "04:32"
status: transcrita
conteudo_id: 9900
video_id: "01309f2b-b019-49b3-8970-faf1a2c4ca31"
temas: []
---

# Implementando o upload da thumb no use case CreateVideo Parte II

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o upload da thumb no use case CreateVideo](../m16-videos-use-cases/f336-m16-a25-implementando-o-upload-da-thumb-no-use-case.md) · [Testando o upload do banner no CreateVideo](../m16-videos-use-cases/f336-m16-a27-testando-o-upload-do-banner-no-createvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui então a gente vai partir para implementar ali, né? A gente já criou todos os objetos que faltavam, todos os componentes que faltavam e agora a gente vai lá no nosso Choose Query, Create Video. A gente já adicionou aqui o nosso ItStorageService. Então, o que a gente fará? A gente vai fazer o seguinte. Aqui a gente já está com algumas variações, né? Inclusive essas carinhas aqui, talvez a gente poderia até passar para um método de relacionamentos. Mas a gente vai, a gente estuda esse factoring nas próximas aulas aí. Mas aqui então o que faremos, né? Se o nosso input.thumb for diferente de NULL, isNotNULL, a gente chama o nosso carinha, o nosso vídeo, perdão, o nosso ItStorageService, eu tenho aqui, ItStorageService.upload e eu passo o que para esse cara?

**[01:08]** Eu vou passar o ID aqui do nosso vídeo, né? Que a gente já criou aqui em cima, cadê? Aqui, o nosso vídeo. A gente já criou um Validate, a gente já criou, então ele já tem o ID. Vou vir aqui, na verdade eu vou fazer o seguinte, vou fazer assim, né? Que vai ser o ID do vídeo, então, vídeo.id, e aí na sequência a gente dá o traço, né? Esse cara eu estou falando da thumb, então traço, thumb, ponto e a extensão. E aí aqui vai vir input.thumb.extension. Esse vai ser o nome do arquivo, na sequência eu preciso do arquivo de fato.

**[01:56]** Então, vai ser o nosso input.thumb.extension. Por que que ele está vendo? CreateVideoInput, Thumb, FileInput. Na verdade o Thumb é o FileInput, e o FileInput tem... Ah tá, é isso mesmo, o nome é FileStream, eu já estava falando, mas não é FileStream. Mas ok, é FileStream sim, é o tipo, é o nome, né? Perfeito, então input.thumb, FileStream, é o que vai vir aqui. E o cancellation token que a gente recebeu ali em cima, cancelation token. Vamos só confirmar aqui se a gente recebeu, recebemos.

**[02:46]** Engraçado ele não ter, o cancelation token. E aqui ele está reclamando, é porque eu posso mandar um await, pra aguardar que ele suba. E uma vez que ele subir, a gente vem aqui, var ThumbURL ThumbURL vai ser igual, é o que ele subir aqui. E aí eu venho aqui e vou no meu vídeo, vídeo.update.updateThumb E atualizo a Thumb, ThumbURL. Bom, em tese é isso que a gente precisava aqui, né? Vamos ver se vai dar certinho, conforme esperado.

**[03:33]** Vem aqui o teste, vamos rodar esse cara. E voilá. É isso, né? Claro, aqui ele retornou o que o mock retornou, mas a gente já está vendo que ele passou aqui, retornou aqui, fez o update certinho, assim por diante, e foi ali pra baixo. Então na próxima aula, a gente vai partir já para o banner, e na próxima aula, depois, a gente vai voltar aqui. Para o banner, e na próxima aula, depois, a gente vai fazer também a questão ali do ThumbHouse, ok? É, esses dois já até daria para a gente tentar fazer em uma aula, mas eu acho que vai ficar bem senso. Então só para a gente quebrar, só para a gente revisar e repassar essa parte aqui mais duas vezes, e depois provavelmente a gente faz um refactor ainda, só para ficar melhor essa parte aqui, né?

**[04:24]** Eu acho que o use case está começando a ficar muito grande. Beleza? E bom, obrigado pessoal por vir mais uma aula e até a próxima. Um abraço.

---

← [Implementando o upload da thumb no use case CreateVideo](../m16-videos-use-cases/f336-m16-a25-implementando-o-upload-da-thumb-no-use-case.md) · [Testando o upload do banner no CreateVideo](../m16-videos-use-cases/f336-m16-a27-testando-o-upload-do-banner-no-createvideo.md) →
