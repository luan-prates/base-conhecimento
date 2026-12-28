---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 15
titulo: "Implementando o método update do gateway de video"
duracao: "02:09"
status: transcrita
conteudo_id: 9775
video_id: "62df1eb2-11cb-46ee-bff3-de4334ee7ce5"
temas: []
---

# Implementando o método update do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Implementando o método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a14-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a16-implementando-o-metodo-findbyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o método update do nosso Gateway. Então, bora lá. Vamos abrir o projetinho aqui, DefaultVideoGateway e a gente tem o update aqui embaixo. O update vai ser muito parecido com esse carinha aqui. Então, eu vou fazer o seguinte, eu vou colocar ele para um método chamado save e aí esse carinha aqui eu vou colocar lá para baixo. Beleza, aqui no update a gente vai chamar o save e esse cara precisa de um transactional também. Perfeito. Um ponto importante, por que o arroba transactional está aqui e não aqui, que é um ponto em comum. Não podemos colocar o transactional aqui porque esse card é um método privado. E ele é um método privado chamado de dentro da classe. O arroba transactional, a anotação aqui no Spring, ele funciona de duas maneiras diferentes, mas a primeira delas é com a op, que é o que a gente está fazendo aqui agora. E esse a op, ele faz um proxy em volta do nosso objeto, mas esse proxy só é chamado de quando alguém chama de fora, como por exemplo o UseCade chamando ele, ele vai bater no proxy, vai abrir a transação e vai entrar no método de dentro. Se o transactional ficar no método privado, o que vai acontecer é que ele vai ser chamado, ele vai ver que no proxy não tem nenhum transactional, então ele não

**[01:43]** vai botar em nenhum lugar e vai ir lá pra baixo de dentro, ele não vai passar mais pelo proxy, que é o proxy que abre a transação e controla. Então por isso que ele tem que estar sempre no método público pra que o proxy consiga entender que ele precisa abrir uma transação. Isso é um conceito muito importante. Bom, e é isso, basicamente isolamos pra cá, em breve a gente vai fazer a nossa integração com o RebGMQ. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a14-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a16-implementando-o-metodo-findbyid-do-gateway-de.md) →
