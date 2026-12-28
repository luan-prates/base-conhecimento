---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 14
titulo: "Objeto de valor para trabalhar com a média do vídeo"
duracao: "03:58"
status: transcrita
conteudo_id: 8214
video_id: "7f98ed5a-bc9f-464f-abcd-f6320e1276f8"
temas: []
---

# Objeto de valor para trabalhar com a média do vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Usar o objeto de valor média na entidade de vídeo](../m20-entidade-video/f338-m20-a13-usar-o-objeto-de-valor-media-na-entidade-de-video.md) · [Objeto de valor imagem para banner do vídeo](../m20-entidade-video/f338-m20-a15-objeto-de-valor-imagem-para-banner-do-video.md) →

## Transcrição

**[00:00]** então agora a gente vai efetivamente criar a nossa lógica aqui para ter justamente o atributo que vai ter o vídeo do vídeo, ou seja, a mídia do vídeo então eu vou duplicar esse método aqui, a gente vai testar agora o próprio objeto de valor, mas o próprio vídeo em si atValueObject, vou ter aqui um mídia, como que eu coloquei aqui, do image, vou colocar bem semelhante atValueObject, vídeo vou chamar esse cara aqui de vídeoFile legal? então aqui eu estou criando um novo objeto de valor que vai ser do tipo vídeoFile, ele também vai ser um tipo mídia, eu estou passando aqui o próprio vídeo com um nome diferente aqui em cima, pera ai, estou mudando errado vou trabalhar neste, mídia ok, eu vou chamar de vídeo, aí de cima aqui eu vou chamar de trailer vou colocar esse teste aqui para ver se não quebrou, não quebrou, maravilha bem aqui no de baixo, então estou criando um novo objeto de valor, que agora vai ser o nosso vídeo vídeoFile, ele também vai ser um objeto de valor, e perfeito, só que eu vou colocar um status diferente aqui

**[01:45]** como eu não tenho um, então não tem perigo de ter erro, vou colocar um completo nesse caso não, vou passar este encodedPath, e beleza, é bom que a gente testa cenário diferente quando eu não passo o encodedPath no nosso objeto de valor, vou passar o nosso vídeo e eu já estou falando que esse cara aqui tem que ser vídeoFile, não trailer a ideia obviamente é que isso não existe, eu vou tentar recuperar, já vou usar esses métodos também eu vou tentar recuperar o vídeoFile, estou verificando se vídeoFile é do tipo, se ele é realmente um objeto de valor do tipo mídia e no final eu tenho que retornar aqui o vídeo, beleza, então eu vou dar aqui, obviamente não vai passar porque a gente não tem um atributo, a gente não tem um método, então vamos criar permanente o nosso atributo vídeoFile na nossa entidade de vídeo, eu vou clicar neste, vídeoFile, também é opcional, no momento que eu criei um novo vídeo nesse caso a gente está determinando, ou seja, o meu domínio está determinando que eu não preciso passar mídia ou seja, eu posso cadastrar simplesmente um vídeo com as informações, com título, inscrição, ano, duração, etc e o vídeo eu posso upload depois, se eu precisasse upload no momento que eu cadastro um vídeo aí esse cara aqui já não poderia ser mais profissional, já seria obrigatório, de todo jeito eu precisaria da mídia do vídeo você percebe que o nosso domínio está indicando exatamente como a gente pode manipular o nosso projeto exatamente isso, ou seja, a gente está atacando a complexidade no coração do nosso projeto

**[03:29]** dependendo como ele vai funcionar aqui, no nosso domínio, beleza, tem que ter essas considerações então agora vamos criar o nosso método, vai para esse cara aqui, exatamente como a gente fez aqui eu vou entrar no vídeoFile, ele pode retornar NULL ou a própria mídia, perfeito já pode ler aqui, se eu rodo agora, passou, ele passou de primeira, maravilha, é isso que a gente precisa

---

← [Usar o objeto de valor média na entidade de vídeo](../m20-entidade-video/f338-m20-a13-usar-o-objeto-de-valor-media-na-entidade-de-video.md) · [Objeto de valor imagem para banner do vídeo](../m20-entidade-video/f338-m20-a15-objeto-de-valor-imagem-para-banner-do-video.md) →
