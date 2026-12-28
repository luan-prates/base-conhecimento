---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 91
titulo: "Testando quando o banner vier null no UpdateVideo"
duracao: "06:00"
status: transcrita
conteudo_id: 10162
video_id: "26556019-0e0e-49d1-a7eb-6ec2f770d6e7"
temas: []
---

# Testando quando o banner vier null no UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o Update do Banner](../m16-videos-use-cases/f336-m16-a90-implementando-o-update-do-banner.md) · [Implementando o update da thumb](../m16-videos-use-cases/f336-m16-a92-implementando-o-update-da-thumb.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai fazer então o inverso do que a gente fez da última vez, né? Vai ser, poxa, e se o meu vídeo já tiver um banner e eu passar o NULL, né? Então é pra ele não atualizar o banner, é pra ele manter o banner como está. E apenas um pequeno errinho aqui de gramática, né, que eu pus... When video has no banner. Mas é errado, é... When video has no banner, né? When video has no banner. Ok, então vamos lá, vai ser exatamente igual a isso aqui. Porém a gente vai passar NULL no banner. E aí o que a gente espera é que ele não altere o banner. Vamos lá. Update video with banner. With banner.

**[00:46]** Update videos. Keep banner. When receive NULL. Ok, mantém o banner quando receber NULL. É no banner ali, fica implícito. Ok, então vamos lá. A fixture, aí aqui eu vou pegar então um vídeo que tenha banner. With all properties, ok? E aí ele vai vir com o banner, né? E aí aqui no banner a gente vai receber NULL então. Então vou deixar bem implícito aqui que a gente vai receber NULL no banner. Ok, quem já recebe NULL no banner, ele não vai precisar do banner path. Repository. Ela vai usar o StorageService. Vai gerar o Output. E aí lá embaixo eu espero que o nosso BannerFileURL esteja o mesmo que o meu ExampleVideo.Banner.FilePath.

**[01:45]** E aí, belezinha? Repository, vou verificar se ele chamou todos, né? O Storage, na verdade aqui eu vou verificar se ele não chamou. Então eu preciso fazer um Verify. Invertido aqui, eu preciso garantir que ele não tenha chamado esse cara por nada. Que vai ser então x.upload, né? Upload. 8.isAnyString, qualquer string como nome. O próximo aqui é o 5String, então 8.isAnyString. É o 5String, não é? Ah, mas é só um String. Então aqui eu posso colocar String mesmo. String, né? E aqui, 8.isAny qualquer cancellation token, né?

**[02:41]** Beleza. Ok, qualquer cancellation token, só ver aqui, vai fechar, beleza. Então aqui, eu preciso só verificar se esse cara, ele não foi chamado nenhuma vez, né? Então, times, never. Que é pra ele não ter sido chamado nenhuma vez. Ok. E aí, aqui o VideoRepository, eu preciso verificar se ele realmente bateu aqui com o Example. ExampleVideo.Banner.Patch.

**[03:29]** Mesma coisa, pra ver se ele continua batendo. E o Anti-Off-Work, verificar se ele se chamou. Beleza. Então é isso. Vamos lá, vamos rodar o nosso teste, pra ver se quando eu passar no ele, ele realmente vai manter, né? Vamos ver aqui o nosso Application, Video, UpdateVideo, UpdateMedia, UpdateVideo. E aqui a gente tem o UpdateVideo.KeepBanner, e tem alguns outros. Vamos rodar pra todo mundo, vamos ver se tá tudo passando. Ah é, teve alguns nomes, né, que eu atualizei. Boa, já passou. Inclusive, esse daqui que é NULL, quando é NULL, então, a gente já sabe que ele vai passar reto e vai manter o que já estava. Beleza. Um outro teste que a gente pode fazer também, é o seguinte, e se eu quiser zerar o Banner?

**[04:18]** Se eu quiser, por exemplo, tirar o Banner? Então, em tese, seria passar um string vazia. Vamos só ver como que tá ali o nosso vídeo, aqui no nosso UpdateVideo mesmo. A gente pode já verificar, lá no Banner. Se o Banner não for NULL, ele vai subir esse cara, e vai vir aqui no nosso vídeo, na entidade raiz de agregação, e fazer um Update. E aí, aqui, ele vai fazer um Update, NewImage. É, mas acho que, na verdade, a gente não precisa remover o Banner. Ele vai apenas substituir, vai ser um cara que vai ser obrigatório. Então, uma vez que a gente colocou o Banner, a gente não remove, a gente só substitui.

**[05:06]** Então, acho que até aí já tá tudo certo, da maneira como está mesmo. Se a gente fosse remover, a gente faria algo ali pra remover, mas acho que não precisa. Se precisar também, enfim, aqui no nosso microserviço aí, não precisaria, mas se precisasse, seria fazer um teste ali pra, na hora que passar string vazia, remover o Banner, ou algo assim. Mas a gente não vai precisar não, ok? Aqui, deixa eu só marcar aqui os que eu tenho certeza que vai vir. Esse daqui pode ter certeza. Beleza, então, vamos ver aqui se tá tudo passando. Bom, tudo passando belezinha, né? Então, a parte aí do Banner, a gente fechou. Aí, a gente lembrando que tem o Thumb e o ThumbHouse, que na próxima aula a gente faz o Thumb.

**[05:52]** Se der certo fechar o Thumb na próxima aula, na outra aula a gente faz o ThumbHouse, beleza? Muito obrigado por estar comigo e até a próxima. Abração, valeu!

---

← [Implementando o Update do Banner](../m16-videos-use-cases/f336-m16-a90-implementando-o-update-do-banner.md) · [Implementando o update da thumb](../m16-videos-use-cases/f336-m16-a92-implementando-o-update-da-thumb.md) →
