---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 2
titulo: "Criando a entidade jpa de castmember"
duracao: "04:50"
status: transcrita
conteudo_id: 9109
video_id: "25a74869-d470-4e68-9489-08cf59bfe2d7"
temas: []
---

# Criando a entidade jpa de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Boas-vindas ao módulo de infrastructure de castmember](../m18-infrastructure-cast-member/f330-m18-a01-boas-vindas-ao-modulo-de-infrastructure-de.md) · [Criando as migrations da entidade castmember](../m18-infrastructure-cast-member/f330-m18-a03-criando-as-migrations-da-entidade-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje vamos começar este módulo com o nosso JPA Entity. Claro, vamos criar aqui o nosso JPA Entity. Então, bora lá. Dentro de infrastructure.src.main.java a gente vai criar aqui uma nova pasta chamada castmember. Dentro dessa pasta a gente vai criar uma outra pasta chamada persistence. Beleza. Dentro de persistence a gente vai criar o nosso castmember.jpa.entity. Bacana. Então deixa eu colapsar pra gente focar aqui no centro da tela. Como a gente já sabe muito bem, a gente precisa dizer o nome da tabela aqui.

**[00:47]** Então vai ser castmembers e a gente precisa anotar com um arroba entity pra dizer que ela é uma entidade do JPA. Que o JPA vai gerenciá-la como uma entidade. A gente vai dar o nome de castmember, porque senão vai pegar o nome padrão castmember.jpa.entity. Bacana. Então a gente vai ter aqui um atributo, o primeiro identificador. Esse aqui é padrão e arroba id aqui. Depois a gente vai ter o name. O name ele é column name e nullable false. Agora a gente vai ter o type. Só que o type ele é castmember type.

**[01:37]** Então a gente vai mapear o próprio enum aqui e vamos colocar um cara chamado enumerated string type. O que é esse cara? Por padrão, se a gente não colocar esse cara, o enumerated string, ele vai pegar o enumerated original. Que é basicamente qual a ordem dos padrões e colocar a ordem em vez do texto. Ou seja, quando for ator ele vai colocar 0, quando for diretor ele vai colocar 1, e assim por diante. Só que isso é ruim porque se alguém vem aqui e modifica a ordem, põe primeiro diretor e depois ator, no banco vai ficar errado, vai ficar invertido.

**[02:26]** Então não é muito bom contar com isso. Eu sempre recomendo colocar string, porque daí vai ficar lá actor, director. Então é mais seguro. Depois disso a gente tem basicamente a parte de auditoria, que eu vou surrupiar daqui. Que são esses dois carinhas aqui. O created at e o updated at. Bom, agora a gente vai precisar criar um construtor vazio, select none. E a gente vai precisar criar um construtor com todos os parâmetros aqui. Beleza. Opa. Finalzinho. Vamos pôr o finalzinho aqui em tudo.

**[03:12]** Beleza. Agora vamos criar os getters and setters. Então só aproveitando pra já, tacar o finalzinho em tudo aqui. Você já tacou o finalzinho hoje? Taca o finalzinho aí em tudo. E por último, vamos criar agora o método helper. O factory método pra gerar um JPA Entity a partir de um cast member. aMember.getId.getValue, aMember.getName, aMember.getType, createdAt, e por último updatedAt.

**[04:03]** E o último método que é o métodozinho pra converter para cast member a partir da instância do cast member JPA Entity. Então, toAggregate, return, castMemberType.with, castMemberId from getId, getName, getType, createdAt, updatedAt. Beleza. Bom, é isso. O nosso JPA Entity está criado. Espero que vocês tenham gostado dessa aula. Vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo de infrastructure de castmember](../m18-infrastructure-cast-member/f330-m18-a01-boas-vindas-ao-modulo-de-infrastructure-de.md) · [Criando as migrations da entidade castmember](../m18-infrastructure-cast-member/f330-m18-a03-criando-as-migrations-da-entidade-castmember.md) →
