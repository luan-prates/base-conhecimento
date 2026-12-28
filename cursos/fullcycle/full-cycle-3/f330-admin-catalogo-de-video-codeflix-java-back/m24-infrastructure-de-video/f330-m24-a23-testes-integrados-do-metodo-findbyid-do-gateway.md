---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 23
titulo: "Testes integrados do método findbyid do gateway de video"
duracao: "04:17"
status: transcrita
conteudo_id: 9911
video_id: "0cdbb235-1c5c-4666-84b1-e22e1442c663"
temas: []
---

# Testes integrados do método findbyid do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Attribute converter customizado para o rating](../m24-infrastructure-de-video/f330-m24-a22-attribute-converter-customizado-para-o-rating.md) · [Testes integrados do método findall do gateway de video pt 1](../m24-infrastructure-de-video/f330-m24-a24-testes-integrados-do-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste do FindById do nosso querido DefaultVideoGateway. Então, bora lá. Vamos abrir o DefaultVideoGatewayTest. Como ele é um FindById, eu acho que a gente pode se basear bastante aqui nesse Create. Então, vamos copiar o Create. Create without relations, mas a gente quer com relations, então vamos copiar esse Create aqui. Vamos trazer lá pra baixo. Given a valid video when calls FindById should return it.

**[00:50]** Ok, então camada de persistência aqui. Beleza, tá bonito, tá bem feito. Gerou o Create, vou mover pra cima. Agora, a gente vai usar esse cara aqui, vai ser na verdade o AVideo. A gente vai persistir ele direto aqui. Legal. Agora sim, a gente vai FinalVar ActualVideo igual VideoGateway.FindById e Video.GetId. E é isso. E aí a gente vai usar o .get aqui, que a gente tem certeza de que ele será retornado.

**[01:41]** E esse cara já não faz mais sentido aqui. A gente só vai acertar as outras propriedades. Então vamos rodar o nosso testezinho. Ele não precisa de Transactional. Ele não precisa de Transactional porque a gente tá chamando o FindById através do Gateway e no Gateway ele tem um arroba Transactional aqui. Então é por isso que ele não precisa. E como imaginado ele passou corretamente. Agora vamos fazer o mesmo cara aqui, só que dessa vez vamos fazer mais simples. Vamos trazer ele aqui sem essas firulas. Essas firulas aqui também não precisamos pra ser mais rápido.

**[02:29]** Aqui a gente vai colocar direto o CategoryId. Aqui a gente vai colocar o GenreId. E aqui será CastMemberId. Essa aqui a gente vai tirar fora também. Vamos persistir ele desse jeito aqui. E a diferença é que a gente vai passar um id inválido. A gente vai passar um novo id gerado pra ser buscado. E a gente não vai chamar o .get aqui, vai retornar o Optional. E a gente vai claramente verificar que este nosso Optional é falso para actualvideo.isPresent.

**[03:15]** Ou seja, vamos fazer o simples, isEmpty. isEmpty.assertTrue. Então ele vai garantir que ele vai retornar um cara vazio porque a gente tá buscando por um id que nem sequer existe. E pra facilitar, na verdade, como a gente nem vai também usar esses expect, a gente pode copiar este aqui mesmo. Vamos trazer ele pra cá. Então eu copiei esse aqui mesmo. Legal, vamos rodar todos os testes aqui. Pra garantir que os dois estão passando bonito.

**[04:00]** Na outra a gente rodou antes, mas agora a gente roda todos. Não tem problema. Legal, então todos os testes passaram com sucesso. FindBad gerado com sucesso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Attribute converter customizado para o rating](../m24-infrastructure-de-video/f330-m24-a22-attribute-converter-customizado-para-o-rating.md) · [Testes integrados do método findall do gateway de video pt 1](../m24-infrastructure-de-video/f330-m24-a24-testes-integrados-do-metodo-findall-do-gateway-de.md) →
