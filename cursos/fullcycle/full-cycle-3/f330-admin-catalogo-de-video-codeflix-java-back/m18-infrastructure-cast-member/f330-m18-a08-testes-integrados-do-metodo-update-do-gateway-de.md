---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 8
titulo: "Testes integrados do método update do gateway de castmember"
duracao: "04:11"
status: transcrita
conteudo_id: 9115
video_id: "08c7246a-2574-4c7c-8682-caba19931af5"
temas: []
---

# Testes integrados do método update do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Implementando o método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a07-implementando-o-metodo-create-do-gateway-de.md) · [Implementando o método update do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a09-implementando-o-metodo-update-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, o teste unitário do método UPDATE do nosso Gateway. Então, bora lá. Deixa eu abrir aqui. A gente tem um métodozinho aqui CREATE. Agora a gente vai fazer o UPDATE. Eu vou copiar e colar o CREATE. Vou renomeá-lo. Esse Cast Member eu vou criar aqui com outra coisa.

**[00:49]** E o tipo aqui eu vou colocar Cast Member Director. E aqui em cima eu vou forçar o Cast Member Actor, pra garantir que a alteração foi refletida. Beleza, aqui o ID. Agora eu vou fazer o seguinte, eu vou persistir esse cara. Cast Member. From a Member. Eu vou executar aqui um SAVE AND FLUSH pra persistir esse cara e garantir que existe apenas um cara no banco. Beleza. Agora, o que a gente vai fazer é o seguinte.

**[01:36]** Vamos colocar esse cara pra uma variável. Ou apenas vamos colocar Current Member. E vamos fazer o assert das propriedades dele. Vind vai ser o nome. E Director vai ser o tipo dele. Só pra garantir que essas propriedades, que são as que mais importam, vão ser alteradas.

**[02:24]** Beleza. A gente vai chamar aqui o Update, passando o Cast Member Ref, OK. E a gente vai chamar o método Update aqui, passando o Expected Name e o Expected Type. Ou seja, a gente colonou o Membro atual, que é esse aqui, e chamou o Update pra atualizar as novas propriedades. Então, esse aqui ficou intacto e não alterado. Beleza. Agora, o que a gente vai fazer é a mesma coisa aqui. Então, o COUNT continua 1. Os valores vão ser estes. Beleza. A única diferença aqui agora é que a gente vai fazer o Assert True para o Membro atual is before o novo Updated Yet do Actual Member.

**[03:21]** Beleza. Do Persisted, a mesma coisa. Então, Assert True, que o Persisted vai ser mais recente do que o Membro recém-criado. Belezinha. Então, é isso. Vamos executar aqui o nosso teste. Ele vai quebrar porque a gente não tem implementado o nosso TDD ainda. Beleza. Então, ele quebrou. Actual Member is NULL. Esse cara aqui é nulo. Mas, na próxima aula, a gente vai implementar de fato e fazer esse nosso teste passar. Espero que vocês tenham gostado.

**[04:06]** Vejo vocês na próxima aula.

---

← [Implementando o método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a07-implementando-o-metodo-create-do-gateway-de.md) · [Implementando o método update do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a09-implementando-o-metodo-update-do-gateway-de.md) →
