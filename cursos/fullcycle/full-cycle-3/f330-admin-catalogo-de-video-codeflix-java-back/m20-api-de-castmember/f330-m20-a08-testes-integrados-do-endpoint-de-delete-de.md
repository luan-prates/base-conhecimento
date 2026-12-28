---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 8
titulo: "Testes integrados do endpoint de delete de castmember por id"
duracao: "03:56"
status: transcrita
conteudo_id: 9277
video_id: "a48fb5a1-a480-4b76-93d4-20da9e768597"
temas: []
---

# Testes integrados do endpoint de delete de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Implementando o endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a07-implementando-o-endpoint-de-atualizacao-de.md) · [Implementando o endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a09-implementando-o-endpoint-de-delete-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai começar o TDD, só que dessa vez é um teste integrado do nosso querido DeleteCastMemberByItsIdentifier, DeleteById da parte de CastMemberAPI. A gente vai testar especificamente a parte das rotas e da controller. Então bora lá, deixa eu achar meu mouse aqui. Então a gente basicamente precisa criar um teste novo. Então bora lá pra baixo. Receitinha de bolo. public void given a valid id when calls deleteById should delete it Ae, bacaninha.

**[01:03]** Agora a gente vai fazer a implementação assim como os demais. Então bora lá. final var expectedId igual 1, 2, 3 Vamos deixar um id meio dummy aqui mesmo. A gente vai usar o doNothing.when DeleteCastMember.executeN Ah, eu já expliquei isso aqui nas outras aulas, mas não custa explicar de novo. E não se esqueçam do given when then. Eu preciso desse doNothing mesmo?

**[01:51]** Não, não preciso. Por que? Porque o DeleteCastMember.useCase já é um mock, um arroba mock. Então ele já é um objeto sem característica alguma, ele já não faz nada. Então eu não precisaria falar pra não fazer nada. Mas pela semante aqui do nosso teste, a gente já faz aqui. final var aRequest igual deleteCastMember.id e acceptMediaType.application.json Legal.

**[02:41]** Bom, vamos executar a request antes, claro. final var response igual a this.mvc.performARequest E a gente tem que pôr o throws lá. Beleza, agora com a response a gente consegue fazer a verificação. E o status is no content. E é isso que a gente precisa validar. E a gente precisa validar que o delete teve uma execução com o nosso id aqui. Excelente. Bom, do ponto de vista do delete, esse é o único método que a gente pode testar.

**[03:27]** Porque em tese todas as ocasiões deveriam retornar sempre um no content. Deu sucesso ou não é um no content. Vamos executar aqui o nosso teste. Provavelmente ele vai quebrar porque a gente nem tem essa rota ainda. Beleza. Ele deve estar com 404, 405 no método do autolaunch. Ok. Então é isso. Na próxima aula a gente vai fazer de fato a implementação. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a07-implementando-o-endpoint-de-atualizacao-de.md) · [Implementando o endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a09-implementando-o-endpoint-de-delete-de-castmember.md) →
