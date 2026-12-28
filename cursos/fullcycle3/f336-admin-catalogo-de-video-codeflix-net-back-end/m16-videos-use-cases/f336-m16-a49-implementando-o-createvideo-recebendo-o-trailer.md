---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 49
titulo: "Implementando o CreateVideo recebendo o trailer"
duracao: "06:56"
status: transcrita
conteudo_id: 10079
video_id: "00960a5e-2e0d-4d48-8052-cf65e0a13772"
temas: []
---

# Implementando o CreateVideo recebendo o trailer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a48-implementando-o-use-case-createvideo-recebendo-a.md) · [Escrevendo o teste para a limpeza no storage referente aos videos](../m16-videos-use-cases/f336-m16-a50-escrevendo-o-teste-para-a-limpeza-no-storage.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na tal, o que a gente vai dar para o segmento, na última aula, a gente fez aqui a questão do nosso vídeo, o upload vídeos mídias aqui, vídeos mídia, né? E a gente fez o cadastro com mídia. Porém, antes da gente continuar, a gente vai fazer só um pequeno refactoring aqui, igual a gente fez com o filename aqui, né? Vamos trazer o filename para esses outros caras aqui também, só para a gente... Beleza, vídeo ID, esse aqui é o ThumbHouse, então o nameof, ThumbHouse, né? E aqui, ThumbHouse também. Aí é ok, eu pego o filename e coloco aqui.

**[00:48]** Beleza, vamos ver aqui o de cima também, mesma coisa, né? Coloco esse cara aqui. E esse daqui é o banner, então, ok até aqui, aqui vai ser banner. Banner, e aqui também banner. Ok, e aqui eu pego o filename. Ok, até aqui. Bom, Thumb, Thumb, vai vir a mesma coisa. Aqui então, ao invés de mídia, a gente vai ter Thumb.

**[01:38]** Opa, apertei aqui o Thumb, aqui também Thumb. E aí ok, vai rodar, e aqui eu vou no filename. Filename. Beleza. E agora só para a gente ter certeza que continua tudo funcionando, beleza, vamos dar o run geral nos testes do CreateVideo. Só para garantir que esse Refractor não vai alterar nada. Bom, tudo passando, Refractor na embelezia. Agora bora então para o nosso trailer, né? Vou voltar lá no nosso teste. CreateVideoTest, ok. Então, a gente fez aqui o nosso CreateVideoWithMedia, e agora a gente vai criar o CreateVideoWithBanner.

**[02:28]** Ok, eu venho aqui, CTRL C, CTRL V, já dupliquei esse cara. CreateVideoWithTrailer. Beleza. Opa, esse G aqui sobrando, por que está dando erro? Acho que aqui é só a questão do atualização do Studio, está um pouco lento para ver que já não está dando mais erro em algumas partes. Mas boa, então beleza, agora a gente tem aí o trailer, né? Vamos só achar ele aqui, Stories, Get, beleza, continua igual. Continua igual, ExpectedMediaName. Aqui eu posso mudar para ExpectedTrailerName.

**[03:19]** Beleza. E ok, vai executar. Aí no output, na verdade no meu input aqui, eu vou passar trailer. E aí no meu output aqui, eu espero que na verdade venha trailer. Aqui, venha trailer. Trailer. Ainda não tem, né? Mas a gente vai colocar. Aqui vem a trailer, beleza. E ExpectedTrailerName mesmo. E aqui eu passo o trailer. Aqui não tem ainda, vamos criar aqui. Ok, criado. Trailer. Media. Trailer.

**[04:05]** Ok, está reclamando, né? Porque ainda não existe, belezinha até aqui. E boa, então vamos lá. Agora o teste está ok, não vai estar passando. Se eu vier aqui no teste e tentar rodar esse cara, vai estar quebrando, não estará nem buildando, porque a gente está vendo aí que os details ainda não estão naquela configuração que a gente colocou ali. Perfeito, então bora de fato criar nessa configuração aqui. Então vamos lá aqui no nosso input primeiro. A gente está recebendo o media aqui, a gente vai receber agora também. Nosso trailer. Vem aqui nesse cara. Trailer. Ok? Beleza, lá no nosso output, mesma coisa. A gente está com o media aqui, a gente vai colocar também o trailer.

**[04:52]** E aí, vídeo.trailer.output. E perfeito, então agora o nosso teste vai rodar, mas a gente ainda não vai receber nada. Quer dizer, ele vai rodar, não vai dar erro de build, mas vai quebrar, porque a gente não está trabalhando com o trailer, então não vai retornar trailer. E boa, quebrando de fato. Então agora a gente vai lá no nosso use case e vamos ajustá-lo. Create video. Mesma coisa que a gente fez aqui, update video to media.

**[05:38]** Vou só duplicar esse cara. Se o input vier com trailer, eu vou criar o filename, pegando aqui do trailer. Aí aqui no input vai ser input trailer. Beleza, upload, filename, input media, file stream. Aqui vai ser trailer, file stream. Belezinha, passando cancelation. E update trailer. E agora a gente roda o teste, é para ele estar passando. Vamos lá, vamos só ver esse cara. E boa, belezinha, o trailer está ali também.

**[06:31]** Então perfeito, a gente já criou, agora a gente consegue passar vídeo e trailer junto no nosso use case do create video, cada gente cria. Se não vier nu, a gente cadastra. E aí, na próxima aula, a gente vai partir para fazer a questão de limpar o histórico desses dois caras. Porque a gente impôs histórico de duas imagens, mas desses dois caras a gente não criou. Se fizer algum erro, a gente volta lá e impõe o histórico. E é o que a gente vai fazer na próxima aula, beleza? Muito obrigado por estar comigo em mais uma aula e até a próxima. Valeu, abração.

---

← [Implementando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a48-implementando-o-use-case-createvideo-recebendo-a.md) · [Escrevendo o teste para a limpeza no storage referente aos videos](../m16-videos-use-cases/f336-m16-a50-escrevendo-o-teste-para-a-limpeza-no-storage.md) →
