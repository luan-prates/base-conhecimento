---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 31
titulo: "Implementando a atualização do status da media"
duracao: "03:03"
status: transcrita
conteudo_id: 9522
video_id: "63f46519-296e-488e-852a-3c5253400c19"
temas: []
---

# Implementando a atualização do status da media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando a entidade Media](../m15-domain-video/f336-m15-a30-implementando-a-entidade-media.md) · [Adicionando Trailer e Media ao agregado Video](../m15-domain-video/f336-m15-a32-adicionando-trailer-e-media-ao-agregado-video.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui, então, a gente vai partir, né, pra gente criar a próxima atualização de status, né? Que é quando a gente recebe o status ali do encoding. Então, vamos voltar aqui na nossa mídia. Mídia test, né? Vai ser mais ou menos parecido com esse carinha aqui. Vamos só tirar esse cara daqui. Beleza! Só que a gente vai fazer dois passos aqui, né? Update as encoded. Encoded, ok? Atualizar como encodado. Update as encoded, ok? Mas aqui a gente vai fazer um outro passo, né, nesse mídia. Ah, na verdade vai fazer exatamente o que a gente fez aqui no teste de cima, né? Update as sentence to encode, só porque o fluxo, pra gente imitar o fluxo, como ele vai ser ali no processo do software, né?

**[00:46]** A gente vai, já pra estar retornando o encode, a gente mandou pra encode em algum momento e chamou esse update as sentence to encode, ok? Então, esse aqui vai ser o nosso range. Aí aqui a gente vai fazer o seguinte, update as encoded e aí vai receber aqui a URL, né? Que a gente vai criar uma outra URL de exemplo aqui, né? Encoded path, encoded example path, né? Example path vai ser igual, exatamente o que eu escrevi ali, get valid media path. Pega esse cara aqui e vamos passar aqui pra ele atualizar também o teto da mídia. E aí, ao final disso, eu espero então que o status seja completed, ok?

**[01:33]** E também, né, que o encoded, né, vamos soltar aqui, que o nosso encoded path should be o nosso encoded example path, ok? Preciso que esses dois carinhas aqui aconteçam, né? Então, bom, o teste tá aqui, tá aqui, né, update as encoded, porém, né, não vai rolar porque esse aqui não existe ainda. Então, vamos lá na nossa mídia pra criar esse cara. Na verdade, eu posso só dar o botão direito aqui, né, create, vai criar aqui, ok? Vai ser void mesmo e aí eu posso estar fazendo aqui, né, o que a gente precisa fazer. Que vai ser, primeira coisa, status, né, eu já vou mudar pra completed e depois eu vou pegar, né, o nosso path. Na verdade, é o nosso encoded path, vai ser igual ao nosso encoded path que a gente recebeu aqui, beleza?

**[02:27]** Bom, e é isso então, vamos ver aí se o nosso teste tá passando. Bom, e na próxima aula, então, a gente parte pra estar colocando, né, as mídias, né, as propriedades de mídia que a gente precisa lá na nossa entidade de raiz de agregação vídeo, beleza? Bom, essa aula aqui foi isso então, foi rapidinha até, né? Espero que você tenha gostado e na próxima aula a gente parte, então, pra colocar essas mídias lá no nosso vídeo e fechar mais essa parte da nossa entidade de raiz de agregação vídeo, beleza? Muito obrigado por estar comigo em mais uma aula e até a próxima, hein? Abração, valeu!

---

← [Implementando a entidade Media](../m15-domain-video/f336-m15-a30-implementando-a-entidade-media.md) · [Adicionando Trailer e Media ao agregado Video](../m15-domain-video/f336-m15-a32-adicionando-trailer-e-media-ao-agregado-video.md) →
