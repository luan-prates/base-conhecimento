---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 22
titulo: "Attribute converter customizado para o rating"
duracao: "04:02"
status: transcrita
conteudo_id: 9910
video_id: "21abba3e-9479-4eb2-836f-2bda75cbee97"
temas: []
---

# Attribute converter customizado para o rating

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Testes integrados do método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a21-testes-integrados-do-metodo-deletebyid-do-gateway.md) · [Testes integrados do método findbyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a23-testes-integrados-do-metodo-findbyid-do-gateway.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje eu vou ensinar pra vocês a como fazer um depara de um enumerado para um valor que vai ser persistido no banco e como fazer o processo inverso do valor que está no banco para um enumerado do java sem usar o enumerated string, então fazendo uma conversão manual customizada. Então bora lá, o primeiro que a gente tem que fazer é vir aqui no vídeo JPA Entity, a nossa entidade de persistência do banco e procurar pelo Rating aqui e vamos tirar esse enumerated string, vamos tirar ele não pode ter mais senão ele não aplica o conversor. Agora vou expandir aqui o menu lateral e a gente vai vir até aqui a entidade e eu vou criar uma nova classe chamada RatingConverter, legal. O que a gente vai colocar aqui? A gente vai falar que ela implementa attributes converter e que converte de Rating para String e a gente precisa implementar os dois métodos dele aqui, que é o convertToDatabaseColumn então eu vou receber o enumerado e vou devolver a coluna, o valor que vai ser persistido naquela coluna e o inverso que é o convertToEntityAttribute, ou seja, eu vou receber o valor que está no banco e converter para o meu enumerado.

**[01:32]** Então bora lá, programação segura, então esse cara pode vir nulo, se for igual a nulo, retorna nulo, do contrário, Attribute.GetName, então a gente vai retornar aqui o nosso GetName, que é o valor interno dele, que é o que justamente vem do front-end, e R, L, 10, e aqui o processo inverso, a mesma coisa, então se DBData for igual a nulo, retorna nulo, do contrário, Rating.of DBData, or else, nulo, perfeito? E aí por último a gente vai colocar ele aqui com o arroba converter e auto apply igual a true.

**[02:29]** Apenas isso, agora vamos lá no nosso default video gateway test, lembra desse teste que estava quebrando? Vamos agora fazer diferente, só pra vocês verem funcionando, a gente vai colocar aqui um Rating de 16, que tem 6 caracteres e em tese quebraria o valor lá no banco, e além disso lá no nosso converter eu vou colocar um breakpoint aqui, vou colocar um breakpoint para vocês darem uma olhadinha aqui. No caso, neste cenário aqui, estamos apenas persistindo, é o melhor, vou fazer o seguinte, vou parar esse cara, vou rodar todos os testes como debug, para ver se cai tanto no convert to EntityAttribute como no convert to DatabaseColumn, né, para ver caindo nos dois, então, olha lá, esse aqui, convert to DatabaseColumn, ele não é nulo, então ele vai passar e aí ele vai retornar, opa, vou continuar, então ele retorna 16, e aí na hora que vem do banco 16, a gente vai buscar e a gente vai retornar o enumerado aqui, é a mesma coisa para o L, L, e assim por diante. Então, dessa forma a gente tem uma customização bem bacaninha, e aí vou voltar esse cara aqui para um randômico mesmo, e os deletes estão prontos. É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a21-testes-integrados-do-metodo-deletebyid-do-gateway.md) · [Testes integrados do método findbyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a23-testes-integrados-do-metodo-findbyid-do-gateway.md) →
