---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Cast Member"
aula: 2
titulo: "TDD da nova entidade de castmember"
duracao: "04:47"
status: transcrita
conteudo_id: 8966
video_id: "d42946a7-7419-4a7f-8e67-c1c61173bd16"
temas: []
---

# TDD da nova entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Cast Member](f330-m16-entidade-cast-member.md)

← [Boas vindas ao modulo de agregado de castmember](../m16-entidade-cast-member/f330-m16-a01-boas-vindas-ao-modulo-de-agregado-de-castmember.md) · [Modelagem da entidade de castmember](../m16-entidade-cast-member/f330-m16-a03-modelagem-da-entidade-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, vamos começar fazendo, ou criando, o nosso domínio de Cast Member. E, claro, assim como todas as outras aulas, os outros módulos, vamos começar fazendo com TDD. Perfeito? Então, vamos expandir aqui o nosso projetinho. Temos as nossas três principais pastas, né? Infraestrutura, Domain e Application. Nesse módulo, vamos estar focados na Domain. Vou abrir primeiro aqui o Main. O Main está igual a gente fez junto até agora. Vamos abrir o Test. A mesma coisa. Eu vou começar criando aqui um package novo no Test, que vai se chamar Cast Member. Tudo junto mesmo. Eu, particularmente, não pego muito bem na minha ótica esse lance de ter duas palavras juntas, tudo com minúsculo. Mas, fazer o que? Infelizmente, eu prefiro assim do que por um underline. Poderíamos quebrar em ponto? Também poderíamos, mas acho que tá ok. Acho que eu já aceitei. Então, vamos deixar assim mesmo. Vamos criar aqui uma nova classe. Então, CastMemberTest, assim como fizemos para os outros. E aqui a gente vai começar a escrever os nossos testes. Vamos quebrar uma linha aqui e receitinha de bolo. Public e Void, o nome do teste e depois o conteúdo. Então, vamos lá. Given a valid params when calls new member, que vai ser o nome do nosso método, o factory

**[01:54]** method, then instantiate a CastMember. Belezinha. Então, aqui o nosso querido teste. E vamos começar. Mesma coisa do que a gente já tá acostumado. Então, final var expectedName, então, Vin Diesel, final var expectedType, igual a CastMemberType.actor. É claro, as coisas vão estar quebradas aqui, porque a gente ainda não fez a implementação. Então, estamos começando pelo primeiro passo do TDD. E é um passo muito importante. Então, final var actualMember, igual a CastMember.newMember, passando expectedName e expectedType. E aí, logo depois, vem as nossas assertions. Deixa eu colapsar isso aqui, para a gente focar aqui no centro da tela. Então, assertions, assertEquals. Primeiro, vamos começar com assertNotNull, assertNotNull actualMember, assertNotNull getId. Agora sim, a gente vem para o assertEquals expectedName, igual a actualMember.getName, expectedType.getType.

**[03:44]** E aí, agora, notNull de novo, do querido getCreatedAt e o getUpdatedAt. E podemos também fazer o seguinte, assertEquals, esses dois caras. É claro, é redundante. Uma vez que a gente verificou que não é NULL, o assertEquals, obviamente, não vai ser NULL. Mas, vamos deixar aqui todos os assertions bonitinhos. Beleza, vamos rodar. Ele vai quebrar, obviamente.

**[04:33]** Não temos a implementação ainda. E agora, na próxima aula, a gente vai criar, de fato, a implementação. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Boas vindas ao modulo de agregado de castmember](../m16-entidade-cast-member/f330-m16-a01-boas-vindas-ao-modulo-de-agregado-de-castmember.md) · [Modelagem da entidade de castmember](../m16-entidade-cast-member/f330-m16-a03-modelagem-da-entidade-de-castmember.md) →
