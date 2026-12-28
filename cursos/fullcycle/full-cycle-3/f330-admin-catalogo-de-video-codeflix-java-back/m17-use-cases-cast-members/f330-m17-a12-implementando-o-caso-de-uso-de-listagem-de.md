---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 12
titulo: "Implementando o caso de uso de listagem de castmembers"
duracao: "04:37"
status: transcrita
conteudo_id: 9048
video_id: "3fcf629f-12eb-48df-82dd-6321ea6ed154"
temas: []
---

# Implementando o caso de uso de listagem de castmembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Testes unitários do caso de uso de listagem de castmembers](../m17-use-cases-cast-members/f330-m17-a11-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Boas-vindas ao módulo de infrastructure de castmember](../m18-infrastructure-cast-member/f330-m18-a01-boas-vindas-ao-modulo-de-infrastructure-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar de fato o nosso ListCastMembersUseCase. Então, bora lá. A gente vai focar agora no source main. Vamos criar um package novo aqui embaixo do retrieve chamado list. E o list também tem um output próprio, então vamos começar com este output, que é ListCastMemberOutput. Beleza. Então, na verdade é o seguinte, é CastMemberListOutput. Esse cara é um record, como já sabemos, ele vai retornar aqui o id, ele vai retornar um name, ele vai retornar o CastMemberType e o CreatedAt.

**[00:59]** O Updated não faz muito sentido aqui na listagem. CreatedAt. Beleza, ele tem o factory method. Então, CastMemberListOutput.from FinalCastMemberAMember. Return new CastMemberListOutput aMember.getId.getValue. aMember.getName. aMember.getType. aMember.getCreatedAt. Beleza, então agora vamos criar a abstração, então ListCastMembersUseCase, como a gente já sabe, SealedAbstractClass, ele vai estender de UseCase, que recebe o search query e retorna um pagination de CastMemberListOutput.

**[02:04]** Ele permite o DefaultListCastMember. Vamos criar a implementação aqui, DefaultListCastMembers, ela é final, então ela não vai poder ser estendida por ninguém e ela estende ListCastMember. Bacana, então temos aqui a nossa A query, vamos injetar aqui o nosso PrivateFinalCastMemberGateway e com a ajuda do IntelliJ vamos instanciá-lo, colocá-lo no nosso construtor. Vamos retornar aqui então, basicamente é DistCastMember.findAll passando a query e aí chamando o map para o nosso ListOutput com o from, o método que a gente criou aqui.

**[03:07]** Bacana, vamos voltar lá para o teste para ver se ele já parou de quebrar, então vamos entrar aqui, beleza, opa, teve algum erro aqui. Então, esse cara retorna os membros, ele retorna um pagination de CastMember, beleza. E não de items aqui, opa, expected, melhor, CastMembers, beleza, e o último, beleza.

**[03:59]** Então vamos aqui rodar os nossos testes e excelente, todos os nossos testes unitários estão passando, vamos aproveitar aqui e rodar todos os testes da nossa application para garantir que todos os testes continuam passando bonito. E olha como é maravilha testes unitários, absurdamente rápido. Então todos os testes já passaram, temos a nossa implementação do ListCastMembers, UseCase e todos os outros. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de listagem de castmembers](../m17-use-cases-cast-members/f330-m17-a11-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Boas-vindas ao módulo de infrastructure de castmember](../m18-infrastructure-cast-member/f330-m18-a01-boas-vindas-ao-modulo-de-infrastructure-de.md) →
