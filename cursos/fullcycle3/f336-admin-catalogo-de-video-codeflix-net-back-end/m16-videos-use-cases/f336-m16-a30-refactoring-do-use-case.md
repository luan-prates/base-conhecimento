---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 30
titulo: "Refactoring do use case"
duracao: "04:34"
status: transcrita
conteudo_id: 9904
video_id: "48bd3d2f-673b-4dec-a385-62beb8da866c"
temas: []
---

# Refactoring do use case

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o upload do ThumbHalf no CreateVideo](../m16-videos-use-cases/f336-m16-a29-implementando-o-upload-do-thumbhalf-no-createvideo.md) · [Testes do use case quando forem enviadas todas as imagens](../m16-videos-use-cases/f336-m16-a31-testes-do-use-case-quando-forem-enviadas-todas-as.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda a mais uma aula. Nessa aula vai ser apenas um refactoring aqui, que a gente vai pegar aqui no application. Application, Use Cases, vamos usar vídeo, Create Vídeo. E aqui, acabou que o Create Vídeo, opa, tem um carinha aqui que não está sendo usado, não sei por que ele está aqui, vamos remover. Mas aqui o Create Vídeo acabou ficando bem extenso, né? Se a gente pega aqui linha 38 até linha 103, 70 linhas aí, enfim, pode ficar difícil de ler. O ideal é que esse cara seja bem fácil de ler, né? E acabe que fique bem explícito o que ele está fazendo. Então o que a gente pode fazer aqui é quebrar um pouquinho.

**[00:45]** O nosso validation aqui, acho que cabe ele aqui, né? A gente não precisa quebrar ele. Mas, por exemplo, aqui a gente pode ver que tem um contexto relacionado aos nossos relacionamentos. Então eu posso vir aqui, fica até estranho, né? Mas é um contexto aqui dos relacionamentos, adicionando os relacionamentos. Então eu posso vir aqui e Extract Method, ok? E o nome desse método vai ser Add Relations, que aí vai ser onde eu adiciono os relacionamentos. Ele fez esse cara ser assíncrono, vamos só entender o porquê que ele fez esse cara ser assíncrono. Eu preciso validar cada categoria, né?

**[01:31]** Então, na verdade, não só Add, né? Validate and Add Relations. Ele vai validar e adicionar os relacionamentos. Então, beleza, esse carinha aqui já ficou bem melhor para ler, né? Validate and Add Relations. E aqui, a gente pode extrair também, num método que seja Upload Image Media. Então vai fazer o upload da mídia das imagens. Então, validei e adicionei os relacionamentos.

**[02:16]** Fiz o upload das imagens, né? Fiz um insert no número do vídeo para o Story. E deu um commit. Então pode ser isso aqui, ok? Aqui também a gente poderia até fazer aqui a questão do validation, a gente jogar ele para um outro carinha, né? Mas isso aqui eu acho que está tranquilo. Portanto, instanciar aqui está bem fácil de ler. Entender que aqui está fazendo a validação está bem fácil de ler. Só aqui que ficou muito grande, muito extenso. Então ficou legal a gente fazer assim, né? Para a gente estar trabalhando um pouco mais simples aqui. Na hora que a gente bater o olho, a gente conseguir entender. Ah, eu quero ver o detalhe do upload das imagens. Eu venho aqui e vejo, ok? Vamos só rodar o teste novamente para ver se continua tudo passando, né? Se isso aqui não vai quebrar nada.

**[03:04]** Perfeito, perfeito. E bom, perfeito até aqui. Então, tudo certinho, né? Só um ponto aqui que a gente vai ter que fazer daqui a pouco, nas próximas aulas, é... Poxa, aqui eu... Beleza, relacionamento aqui eu não criei nada no banco ainda. Eu fiz upload das imagens, mas digamos que na hora que eu for dar insert, ocorreu algum erro, por algum motivo, aconteceu algum problema. Ou eu fiz upload da primeira imagem e a segunda imagem deu um problema para fazer upload. Então, eu preciso aqui embaixo, né? A gente vai trabalhar uma maneira de limpar as imagens, né? Para não ficar salvando ali coisas que não estejam...

**[03:49]** Que eu acabei nem criando, nem salvando, né? Então eu tenho que voltar lá e limpar aquela imagem. Então, nas próximas aulas a gente vai trabalhar. Na verdade, na próxima aula a gente já trabalha essa parte aí de limpar as imagens em caso de erro, né? Porque a gente subiu, vai que dá um erro aqui no insert, né? Dá um conflito, alguma coisa assim. Eu preciso voltar lá e apagar as imagens. Só para não ficar ali, entre aspas, lixo, né? No nosso storage ali, cobrando. Beleza? E é isso que a gente vai fazer na próxima aula, então. Obrigadão, pessoal, comigo. Esse efecto aqui, acho que foi... É legal. É legal a gente sempre bater o olho ali e falar... Poxa, isso aqui está muito grande, vamos diminuir. Claro que a classe em si, né? Ela está um pouquinho grande ali, 150 linhas. Mas não tem muito o que fugir, né? Esse cara, ele é bem grandinho. Beleza? Bom, espero que vocês tenham gostado e até a próxima aula. Abração, valeu!

---

← [Implementando o upload do ThumbHalf no CreateVideo](../m16-videos-use-cases/f336-m16-a29-implementando-o-upload-do-thumbhalf-no-createvideo.md) · [Testes do use case quando forem enviadas todas as imagens](../m16-videos-use-cases/f336-m16-a31-testes-do-use-case-quando-forem-enviadas-todas-as.md) →
