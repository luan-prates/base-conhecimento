---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 11
titulo: "Usando objeto de valor de imagem para thumbhalf"
duracao: "02:26"
status: transcrita
conteudo_id: 8211
video_id: "5caa94f7-36f2-4588-b024-001dfb65407b"
temas: []
---

# Usando objeto de valor de imagem para thumbhalf

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Criar objeto de valor de imagem](../m20-entidade-video/f338-m20-a10-criar-objeto-de-valor-de-imagem.md) · [Criar objeto de valor de média](../m20-entidade-video/f338-m20-a12-criar-objeto-de-valor-de-media.md) →

## Transcrição

**[00:00]** Lembra que eu falei que a gente tem dois tipos de imagem aqui? A imagem full, que é a imagem full do vídeo, que é a própria thumb do vídeo. E a gente vai ter também a thumb dividida, para quando estiver na resolução menor. Então, logo, a gente tem que criar esse nosso outro atributo, da nossa classe de vídeo, da nossa entidade de vídeo. Então, para isso, eu vou copiar esse teste daqui. Vamos dar um nome aqui, teste value of image. Agora a gente cria esse nosso ThumbHalf. Então, logo aqui, eu não vou passar mais o ThumbFile, até posso passar, não muda nada para a gente, como a gente já testou lá em cima. Então, agora eu tenho que falar que lá tem que ter também um outro, ou seja, um outro atributo, chamado ThumbHalf, que também vai ser opcional.

**[00:47]** E nem sempre eu vou passar ele, às vezes vou passar, às vezes não. Vai ser do tipo image, e aqui eu estou passando também o nosso objeto de valor. Logo, primeira coisa, eu estou garantindo que vai ter esse nosso atributo. Então, se eu faço agora get ThumbFile, ThumbHalfFile, ou simplesmente ThumbFile, ThumbHalf. Ele vai nos dar certinho, como a gente fez os nossos testes daqui. A gente até poderia fazer um teste para ver se eu tentar reparar o ThumbHalf e retornar NULL, mas não precisa, porque a gente já sabe que o valor de full dele é NULL, a gente não obrigou ele a ter valor no atributo. Tanto é que os outros testes aqui para cima a gente não passou, e não deu erro, então está tudo certo. Então, o que a gente faz agora?

**[01:34]** O objeto de valor já está ok, pelo menos por enquanto. Agora eu venho aqui e crio, posso até copiar aqui. Também vai ser do tipo image, porém agora com o nome de ThumbHalf. Com o valor de full de NULL. Maravilha! Vem aqui, duplico este método. Retorna justamente o nosso ThumbHalf. E aqui também retorna o nosso ThumbHalf. Agora sim. Vou rodar aqui agora. Tem que passar, podia ter rodado o teste antes. Não passou.

**[02:20]** Aliás, passou. E é isso que a gente precisa. Então é isso aí, e bora para a nossa próxima aula.

---

← [Criar objeto de valor de imagem](../m20-entidade-video/f338-m20-a10-criar-objeto-de-valor-de-imagem.md) · [Criar objeto de valor de média](../m20-entidade-video/f338-m20-a12-criar-objeto-de-valor-de-media.md) →
