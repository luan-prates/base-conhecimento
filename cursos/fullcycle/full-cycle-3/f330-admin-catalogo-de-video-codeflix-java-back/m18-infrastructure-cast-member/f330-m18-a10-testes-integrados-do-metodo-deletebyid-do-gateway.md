---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 10
titulo: "Testes integrados do método deletebyid do gateway de castmember"
duracao: "03:33"
status: transcrita
conteudo_id: 9117
video_id: "c7bc95dc-67f2-437a-9f7f-d78e64f76c05"
temas: []
---

# Testes integrados do método deletebyid do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Implementando o método update do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a09-implementando-o-metodo-update-do-gateway-de.md) · [Implementando o método deletebyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a11-implementando-o-metodo-deletebyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer, o TDD, os testes unitários do método de deleteById. Então, bora lá. Vamos fechar aqui a implementação do Gator e vamos focar aqui nos testezinhos. A gente já tem dois grandes testes, que é o de criação e o da atualização. Agora a gente vai criar outros dois, que são o cenário feliz do delete e o cenário triste do delete, que é passando um id inválido. Então, o primeiro deles é given a valid cast member when calls deleteById should be deleted. E aí o segundo é given an invalid id when calls deleteById should be ignored. Ou seja, ele não deveria fazer nada, nem retornar erro, só retornar um sucesso.

**[01:27]** Então, bora lá. given when then. Vamos passar esse cara aqui pra baixo também. O given aqui deste primeiro é simples. Então, castmember.newMember. Vamos colocar aqui, opa, nametype. Então, finalvar a member. Legal. Então, agora a gente vai persistir esse cara. Então, castmemberrepository.saveandflush castmember.fromamember. Bacana. Vamos copiar aqui o assert. Então, a gente vai verificar que no banco tem um cara persistido. Depois, a gente vai verificar que no banco não tem ninguém persistido. E a gente vai agora chamar a execução do nosso gate.deletedById passando a member.getId. Legal. A gente vai fazer algo muito parecido aqui embaixo, só que aqui a gente não vai passar o id correto. A gente vai passar um castmemberid. Qualquer aqui e a gente vai garantir que no banco continua havendo ainda uma implementação, um cara lá porque a gente passou um id inválido. Beleza. Vamos executar esses dois métodos,

**[03:10]** esses dois testezinhos. Quer dizer, a gente está executando todos os testes da classe, esses dois vão quebrar. Beleza. Um passou porque ele é realmente super dummy, então ele vai continuar existindo um cara no banco, mas esse aqui quebrou. Então, a aula é essa. Esses foram os 3Ds do deleted. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o método update do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a09-implementando-o-metodo-update-do-gateway-de.md) · [Implementando o método deletebyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a11-implementando-o-metodo-deletebyid-do-gateway-de.md) →
