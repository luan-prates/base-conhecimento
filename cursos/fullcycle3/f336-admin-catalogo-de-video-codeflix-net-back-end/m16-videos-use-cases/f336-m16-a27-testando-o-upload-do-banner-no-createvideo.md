---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 27
titulo: "Testando o upload do banner no CreateVideo"
duracao: "07:03"
status: transcrita
conteudo_id: 9901
video_id: "add09c6f-7517-401f-8c1d-4902d8a191e5"
temas: []
---

# Testando o upload do banner no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o upload da thumb no use case CreateVideo Parte II](../m16-videos-use-cases/f336-m16-a26-implementando-o-upload-da-thumb-no-use-case.md) · [Implementando o upload do banner no CreateVideo](../m16-videos-use-cases/f336-m16-a28-implementando-o-upload-do-banner-no-createvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui, a gente vai dar para o segmento, né? A gente fez aqui o da Thumb, esse que é o primeiro que a gente fez. Agora a gente vai fazer um outro carinha aqui que vai ser o do Banner. Mas antes da gente partir para o teste aqui do upload do Banner, vamos organizar algumas coisinhas aqui. Uma dessas coisinhas que a gente pode ver aqui... Beleza, né? Opa! Na verdade é o segundo aqui, né? Esse carinha aqui... O Thumb, esse cara aqui, né? Bom, a gente pegou um exemplo String e criou aqui também um ThumbFileInput, ok?

**[00:50]** E o AspectThumbName. Esses carinhas todos aqui, a gente pode passar ali para a nossa fixture, né? Até para não precisar ficar trabalhando com o MemoryString, etc. A gente já traz um FileInput ali de exemplo. Então, vamos puxar esse cara aqui. Esses dois aqui, ThumbFileInput e esse String. O String aqui... Até que o AspectThumbName aqui, ele está tranquilo, né? Posso até botar aqui JPG, só para... Nem preciso desse cara. Beleza! Aqui é a Thumb, ele vai dar erro.

**[01:35]** Beleza! Então, vamos lá na nossa fixture. Na verdade, CreateVideoTestFixture, né? A gente tem aqui o nosso CreateValid, CreateVideoInput. A gente vai criar um outro carinha, que vai retornar um FileInput. E aí, esse cara vai retornar o mesmo, vai ser GetImageValidFileInput, ok? E esse cara, a gente pode fazer... Na verdade, a gente pode... Vamos ver aqui. Vamos fazer ele com um body normal, né? E aí, a gente dá um return nesse cara aqui.

**[02:20]** Acho que vai até ser melhor. E a diferença é que aqui, a gente pode chamar esse cara de FileInput. File... Input. Ok, aí ele vai criar. E beleza, ele retorna esse cara. Na verdade, é para fazer no comando daqui, mas vai ficar mais fácil ler assim. Então, beleza. GetImage... GetValid... Acho que fica invertido melhor, né? GetValidFileInputImage. Get... Pra GetValidImageFileInput. Vai ficar melhor. Então, ok. Então, lá no nosso... Voltando lá no nosso teste.

**[03:09]** Aqui. Aqui, a gente pode usar a fixer. Fixer.getValidImage... ImagePack... Ah, engraçado. Vamos voltar aqui. Eu acho que eu posso ter usado o cara errado, então. Ah, tá certo. Public... E pensando bem, esse cara aqui, né, ele é um cara. Que eu posso colocar lá naquele carinha que a gente está... Fazendo um share aqui. Porque esse cara aqui, eu vou usar em outros, né?

**[03:57]** Então, eu posso colocar ele aqui. Beleza. Vamos lá no nosso... CreateVideotest. Aqui, CreateVideotest. Beleza. GetValidImageFileInput. GetValidImageFileInput. Beleza. A gente cria um input aqui. Belezinha. E boa. Perfeito. Então, agora é só confirmar se está passando. Está passando, né? Vamos ver.

**[05:03]** Bom, continuou tudo passando. Belezinha. Então, vamos criar aqui o teste agora do banner, né? Vai ser bem parecido, mesma coisa praticamente. Vamos colocar aqui embaixo. CreateVideoWithBanner. A diferença vai ser que agora a gente vai colocar o banner, né? Em vez de ser o... Em vez de ser ali a nossa... A nossa thumb. Então, vou vir aqui. Em vez de thumb, vai ser banner. Ele provavelmente vai dar erro, né? Porque não tem.

**[05:48]** Vou ter que vir aqui e criar também. Mesma coisa. Vai ser o banner. Banner. Ok. Por enquanto, não. Mas a gente vem aqui. Adiciona o banner. Banner. Beleza. Vai dar erro. Mas faz parte do teste aí. Então, vamos voltar aqui. Beleza. Coloquei o banner. Aqui eu fiz o nosso expect de... BannerName dessa vez. Expect de BannerName vai ser banner. Banner.jpg E aí no mock vai retornar o nosso expect de BannerName. E lá embaixo tem que bater, né?

**[06:33]** E aqui, na verdade, quem tem que bater é o banner. Ok. Então, a gente já sabe também que a gente vai ter que adicionar aqui o banner no output, né? E também ali no input. Então, perfeito. Por ora, no teste, é isso, né? Acho que eu vou quebrar, pra não ficar muito grande, né? A aula. Eu vou quebrar essa aula em duas. E na próxima a gente parte lá pra implementar ali no nosso use case. Beleza? Muito obrigado e até a próxima aula. Valeu. Abração.

---

← [Implementando o upload da thumb no use case CreateVideo Parte II](../m16-videos-use-cases/f336-m16-a26-implementando-o-upload-da-thumb-no-use-case.md) · [Implementando o upload do banner no CreateVideo](../m16-videos-use-cases/f336-m16-a28-implementando-o-upload-do-banner-no-createvideo.md) →
