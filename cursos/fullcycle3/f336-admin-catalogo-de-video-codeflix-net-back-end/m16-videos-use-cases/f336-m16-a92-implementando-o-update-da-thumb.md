---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 92
titulo: "Implementando o update da thumb"
duracao: "05:37"
status: transcrita
conteudo_id: 10163
video_id: "67e4636e-33dc-40ef-bd5c-a2bf201cb348"
temas: []
---

# Implementando o update da thumb

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando quando o banner vier null no UpdateVideo](../m16-videos-use-cases/f336-m16-a91-testando-quando-o-banner-vier-null-no-updatevideo.md) · [Testando quando a thumb vier null no UpdateVideo](../m16-videos-use-cases/f336-m16-a93-testando-quando-a-thumb-vier-null-no-updatevideo.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula a gente vai dar prosseguimento. Então, na última aula a gente fez a criação do banner, né? O update do banner para cadastrar um novo banner, quando não tem. E quando a gente já recebeu o banner nu, manter o banner ali. Agora a gente vai fazer, então, esse mesmo carinha aqui, que a gente fez aqui. Só que vai ser do nosso thumb, né? Da nossa thumb aqui. Vamos só criar aqui o novo cara. Tchê, tchê, tchã! Então, esse aqui, opa! Vou deixar aqui. Update video with thumb when video has no thumb. Ok, update video with thumb when video has no thumb. Ok.

**[00:50]** Agora, exemplo vídeo, ok? O input, né? Create valid input, é exemplo. Ok, e aqui banner, em vez de banner vai ser thumb. E aí, mesma coisa, get valid image file input. Aqui, na verdade aqui eu vou pôr só path. Vai ser igual a storage, agora thumb. Input.thumb. Context extension, ok. Vídeo setup, ok. Exemplo id, belezinha, retorno vídeo. Storage and service, né? O storage quando ele der upload, aqui, vai ser name of thumb.

**[01:40]** Thumb, input, e aqui vai ser thumb também. Belezinha. Opa! E vem, ok. E vem também no conservation, aí eu rodo. Verifico aqui, né, se ele realmente, na verdade em vez de banner aqui vai ser thumb. Sampaio URL, segue ao path, ok. Video repository é para não ter chamado. Verifico se ele chamou ali o nosso storage service. O video repository, aqui, é para ele chamar com a thumb, na verdade, agora. Batendo com o path, ok. E ok. Beleza, o Unity Upwork certinho. Vamos ver, então, se vai rolar esse carinha.

**[02:26]** A gente vem aqui, é esse cara, né, update videos with thumb. Vem vídeo resultante, quando o vídeo não tem thumb, eu vou lá e atualizo, né, colocando a thumb nele. Não vai ir rodando, né, por quê? Faltam alguns carinhas para a gente implementar, então vamos lá implementar esses caras. Primeiro aqui, né, thumb e a gente não tem esse create valid input recebendo thumb. Então vamos criar. Esse cara aqui tem que receber thumb também. Ok, thumb, vai passar thumb aqui também. Vai reclamar, é que o Neo não recebe thumb.

**[03:11]** Então a gente vai fazer a mesma coisa aqui, vai começar a receber. E aqui a gente chama esse cara de thumb. Beleza. E ok. Thumb aqui, fechou, belezinha. A gente passou a thumb para lá, vamos ver se esse cara vai rodar. Está faltando mais alguma coisa, acho que deve estar faltando alguma coisinha, vamos ver. Não, passou no build, agora está. E não passou, né, não passou por quê? Bom, esperava, né, que o thumb, file, url, alphas, storage, barra, thumb, jpg, mas não encontrou nada, né. Claro, a gente já não implementou no nosso case, agora bora partir para alterar o nosso código de produção. Apesar que a gente já alterou ali do input, né.

**[03:57]** Então eu vou ver aqui, no meu thumb, update video, update video, update video input, né. Aqui no update video que vai estar. E eu faço a mesma coisa, esse upload images media, eu crio um segundo cara desse. Que vai ser o cara que vai receber a thumb. Vamos ver aqui, thumb. Se a thumb não for nulo, filename, storage, create, video id, video, ponto. Thumb, ok. Input, ponto, thumb. E aqui a gente pode já dar um... Ah, beleza, não precisa da exclamação, é porque ele sabe que a gente não já testou. Aqui a gente faz o thumb url. Thumb url.

**[04:43]** Upload. Input, banner, fivestream. Aqui é a thumb, na verdade, agora. Translation token, atualiza, update banner. Na verdade, é update thumb agora. E, belezinha. Então, em tese, agora, é para o nosso teste passar bonitinho. Vamos lá, novamente. Falar para o mundo aqui, né, ver se continua tudo igual. Tudo passando, né. E botar uma atenção aqui no nosso update video thumb. When video has no thumb. E boa, agora passou também, né. A questão aí da thumb, né, foi atualizada bonitinho. Ok? Bom, essa aula aqui, vou fechando, né, vai ficar cinco minutos mesmo. E na próxima aula a gente parte só para fazer aquele teste do quando for nu, né. E quando eu não passar.

**[05:28]** Será que já vai estar acontecendo? Será que já vai acontecer? E é isso aí, a gente vai testar na próxima aula, beleza? Obrigado por estar comigo em mais uma aula. E até a próxima. Abração, valeu!

---

← [Testando quando o banner vier null no UpdateVideo](../m16-videos-use-cases/f336-m16-a91-testando-quando-o-banner-vier-null-no-updatevideo.md) · [Testando quando a thumb vier null no UpdateVideo](../m16-videos-use-cases/f336-m16-a93-testando-quando-a-thumb-vier-null-no-updatevideo.md) →
