---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 4
titulo: "Cobrindo com demais cenários de teste o caso de uso de criação de castmember"
duracao: "05:08"
status: transcrita
conteudo_id: 9040
video_id: "5fe2d07f-c088-4b9d-9f2f-35828940e1b7"
temas: []
---

# Cobrindo com demais cenários de teste o caso de uso de criação de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Implementando o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a03-implementando-o-caso-de-uso-de-criacao-de.md) · [Testes unitários do caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a05-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula passada a gente fez a implementação de fato do nosso caso de uso de criar um Cast Member. E agora restou fazer, cobrir com mais cenários de teste a nossa classe. Afinal a gente fez um TDD, mas fizemos um TDD apenas do cenário feliz. Então vamos agora codificar o restante dos cenários. E detalhe pessoal, o correto na verdade seria ter feito um TDD completo. Ou seja, eu fazer todos os testes antes e depois criar a implementação do caso de uso. Mas como eu incluí o Faker na mesma aula, ela ficaria muito grande. Então por isso a gente separou em dois.

**[00:46]** Eu vou cobrir agora os testes aqui. Mas o correto é fazer o TDD antes também. Então vamos lá, vamos fazer um próximo teste que é o teste do cenário infeliz. Então, given an invalid name, when calls createCastMember, should throwsNotificationException. Bacana, então ele é um teste. E aí vamos começar aqui então. No given, finalStringExpectedName é nulo, afinal o nome é inválido.

**[01:44]** FinalVarExpectedType é igual a fixture.CastMember.Type. Aqui é indiferente. Agora vem o finalVarExpectedErrorMessage. Então qual é a mensagem de erro. E finalVarExpectedErrorCount. O count e a mensagem. Quantas erros a gente espera? Apenas um. E qual é a mensagem? Name should not be nulo. Bacana. Vamos fazer a mesma coisa aqui em cima. Então, instanciar o nosso comandinho.

**[02:32]** E o given é apenas isso. Agora a gente vai chamar o nosso caso de uso. Mas a gente precisa fazer uma tratativa aqui que é assertThrowsNotificationException. E isso aqui. Então, actualException. Agora aqui embaixo a gente vai fazer os nossos assertions. Então assertNotNull, actualException. Assert equals expectedErrorCount.getErrors.size. E expectedErrorMessage.getError.0.message.

**[03:25]** Bacana. Vamos executar esse nosso testezinho. Bom, ele já passou. Que rápido. Adoro teste unitário. E a gente também pode colocar um verify aqui também. VerifyCastMember.timeIsZero.createN. Então, pra ter certeza de que não foi chamado nenhuma vez, a gente usa o N. Porque se a gente coloca um EQ aqui e for um objeto diferente, ele vai dar como 0 também. É uma informação falsa. Então a gente sempre usa N pra garantir que de fato nenhuma vez foi chamado com nenhuma variação de objeto. Bacana.

**[04:11]** Então agora a gente vai fazer a mesma coisa, mas pro type. Então eu vou até copiar e colar. GivenAnInvalidType. Aqui agora o var vai ser fixture.name. E o expectedType vai ser o CastMemberType de NULL. Show de bola. Type. Bacana. Vamos executar esse nosso teste pra garantir que ele também está passando. E é isso. Fizemos aqui nossos cenários infelizes. Vamos rodar a nossa classe inteira.

**[04:59]** Bacana. Tá tudo passando bonitinho. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a03-implementando-o-caso-de-uso-de-criacao-de.md) · [Testes unitários do caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a05-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) →
