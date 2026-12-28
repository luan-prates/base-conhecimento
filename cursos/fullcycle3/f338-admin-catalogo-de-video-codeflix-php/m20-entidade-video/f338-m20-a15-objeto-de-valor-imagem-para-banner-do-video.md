---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 15
titulo: "Objeto de valor imagem para banner do vídeo"
duracao: "02:35"
status: transcrita
conteudo_id: 8215
video_id: "cfca24d0-0ef4-426c-b391-76dc32316d17"
temas: []
---

# Objeto de valor imagem para banner do vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Objeto de valor para trabalhar com a média do vídeo](../m20-entidade-video/f338-m20-a14-objeto-de-valor-para-trabalhar-com-a-media-do.md) · [Validação manual na entidade de vídeo](../m21-notification-pattern/f338-m21-a01-validacao-manual-na-entidade-de-video.md) →

## Transcrição

**[00:00]** revisando aqui a entidade, nossa entidade de vídeo, eu vi que ainda faltou um outro tipo de caso aqui, que é justamente, a gente já tem aqui a imagem, vai ter a Thumb, a ThumbHalf que é justamente para quando é uma resolução menor e falta também o próprio banner. Então, antes de definir esse nosso treboso aqui, eu vou fazer um teste para garantir que vai ter esse cara, como a gente fez aqui pegar um de image, que a gente precisa testar, como é que eu estou no teste unitário vou pegar esse aqui, vou duplicar esse teste agora vou testar o objeto de valor para banner.file logo, eu vou falar que aqui eu preciso ter essa propriedade, chamada banner.file que vai ser do tipo objeto de valor, e aqui eu estou passando o nosso banner nos nossos testes, eu vou precisar ter um método lá, que recupera o banner.file vou verificar se ele é do tipo image, e quando eu tentar recuperar ele, ele tem que devolver aqui o banner. Perfeito. Seu roda, obviamente, não vai passar, e vamos fazer passar para esse teste então, vamos criar aqui o nosso novo atributo, vou criar ele aqui como um mês de imagem, vou criar na mesma sequência para ficar organizadinho, imagens, vídeos, tudo bem organizadinho. Então, eu fiz aqui file, e agora é só criar um método aqui embaixo, e logo depois do Thumb

**[01:46]** Perfeito. Modo teste, opa, falhou, o teste está retornando NULL, e esse aqui retornou NULL porque eu ainda estou pegando o Thumb errado, tem que pegar aqui o banner.file Modo de novo, e maravilha, passou, exatamente o que a gente precisa. Agora a nossa entidade de vídeo ela está quase pronta, bem rica aqui, o que a gente precisa. Esse Date aqui também, se quiser jogar ele para baixo pensando na melhor relação de como vai ficar essas colunas do banco, embora a gente não tenha que pensar nisso ainda fica até o que der, o que importa para a gente é que a nossa entidade de vídeo ela está bem modelada, com tipos bem ricos, e assim que tem que ser

---

← [Objeto de valor para trabalhar com a média do vídeo](../m20-entidade-video/f338-m20-a14-objeto-de-valor-para-trabalhar-com-a-media-do.md) · [Validação manual na entidade de vídeo](../m21-notification-pattern/f338-m21-a01-validacao-manual-na-entidade-de-video.md) →
