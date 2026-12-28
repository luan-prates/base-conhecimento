---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 8
titulo: "Implementando o caso de uso de delete de castmember por id"
duracao: "02:12"
status: transcrita
conteudo_id: 9044
video_id: "1005e2f9-edb8-4bc3-8db6-2b270af9b462"
temas: []
---

# Implementando o caso de uso de delete de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Testes unitários do caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a07-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a09-testes-unitarios-do-caso-de-uso-de-get-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar de fato o caso de uso de deletar um castmember por id. Então, bora lá pro packagezinho main. Aqui a gente tem um castmember, vamos criar um novo pacote chamado delete. E aí vamos criar uma nova classe chamada deleteCastMemberUseCase. Como a gente já aprendeu, ela vai ser sealed e abstract. Ela vai estender de unit useCase e vai receber uma string. Ou seja, ela não retorna nada, mas ela recebe uma string.

**[00:46]** Ela permite que o default delete useCase a estenda. Então, estende de deleteCastMember, ela vai ser final e aí tem os métodos aqui dentro. Então, final and id, private finalCastMemberGateway, final and object.requires none. Então, já temos aqui o nosso gateway e basicamente o que precisamos fazer é chamar o castmember gateway passando um castmember id a partir do id que a gente recebeu.

**[01:35]** Então, esse caso de uso é simples assim. Vamos até o nosso teste, vamos rodar todos os testes aqui, vamos ver se está tudo passando bonitinho. E, excelente, já temos os três testes passando bonitinho, celular infeliz e dois tristes. Então, é isso. A implementação é muito simples, assim como a do get e a do find, porque é basicamente passar para frente o que veio e mapear o resultado. Nesse caso nem precisa mapear porque é void. Mas espero que vocês tenham gostado de qualquer forma e vejo vocês nas próximas aulas.

---

← [Testes unitários do caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a07-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a09-testes-unitarios-do-caso-de-uso-de-get-de.md) →
