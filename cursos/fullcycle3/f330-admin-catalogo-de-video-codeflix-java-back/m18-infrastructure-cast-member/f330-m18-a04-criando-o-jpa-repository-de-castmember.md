---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 4
titulo: "Criando o jpa repository de castmember"
duracao: "03:09"
status: transcrita
conteudo_id: 9111
video_id: "8fb76482-dd4f-46e7-8b7a-a4b3f29c15ca"
temas: []
---

# Criando o jpa repository de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Criando as migrations da entidade castmember](../m18-infrastructure-cast-member/f330-m18-a03-criando-as-migrations-da-entidade-castmember.md) · [Criando a implementação do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a05-criando-a-implementacao-do-gateway-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje é uma aula um pouquinho mais rápida, porque a gente vai criar o nosso repository apenas. Então, bora lá. O repository, lembrando que ele é uma interface, que ela é implementada automaticamente, dinamicamente, pelo Spring em tempo de execução. Então, quando a aplicação sobe, ele instancia um SimpleJPAEntity, que é esse cara, SimpleJPAEntity, ou melhor, SimpleJPARepository. Bacana. Então, esta classe é a classe que ele gera para cada um dos nossos repositórios, implementando as nossas interfaces, tá vendo?

**[00:55]** Essa é a mágica, né? E do nosso ponto de vista, a gente implementa apenas a interface. Então, bora lá. Vamos criar o CastMemberRepository. Legal. Esse cara, ele vai estender o JPARepository, e ele vai ter aqui o CastMemberType, e o segundo parâmetro, que é o tipo do identificador, vai ser uma string. Bacana. Agora, para o retorno, a gente vai retornar, então, a gente vai criar um novo método, que é o método da paginação. O método do search, o findAll, paginado e com critérios dinâmicos, que a gente está fazendo para todos os nossos entidades. Então, ele vai retornar um page de CastMemberJPAEntity, esse page, findAll, recebendo especification de CastMemberJPAEntity, especification, deixa eu colapsar aqui, e o segundo parâmetro, que é o pageable, então, chamado de page, que vão ser os valores da paginação atual. E o specification, que é o where, os critérios dinâmicos.

**[02:20]** Bom, é isso. Temos aqui o nosso JPAEntity. Vamos aproveitar para já incluí-lo também aqui no nosso MySQLCleanupExtension. Então, vamos colocá-lo aqui, CastMember, CastMemberJPAEntity, opa, CastMember, Repository, bacana, e agora sim, ele vai também deletar do nosso repositório toda vez que um teste passar, então, a gente garante o cleanup aqui pra gente. Então, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando as migrations da entidade castmember](../m18-infrastructure-cast-member/f330-m18-a03-criando-as-migrations-da-entidade-castmember.md) · [Criando a implementação do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a05-criando-a-implementacao-do-gateway-de-castmember.md) →
