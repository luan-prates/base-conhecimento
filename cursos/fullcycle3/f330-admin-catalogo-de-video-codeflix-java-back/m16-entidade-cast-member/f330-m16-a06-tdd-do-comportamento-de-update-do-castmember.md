---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Cast Member"
aula: 6
titulo: "TDD do comportamento de update do castmember"
duracao: "08:17"
status: transcrita
conteudo_id: 8970
video_id: "c114b7aa-93dd-4c81-b33e-c3ec393e41f0"
temas: []
---

# TDD do comportamento de update do castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Cast Member](f330-m16-entidade-cast-member.md)

← [Implementando o castmember validator](../m16-entidade-cast-member/f330-m16-a05-implementando-o-castmember-validator.md) · [Implementando o comportamento de update do castmember](../m16-entidade-cast-member/f330-m16-a07-implementando-o-comportamento-de-update-do.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar, começar o TDD do método de update, o comportamento de atualizar o nosso Cast Member. Então bora lá, já estou aqui na classe de testes, então vou começar aqui. Vou expandir, esse cara escondeu o menu lateral pra gente focar aqui no centro da tela. public void given a valid cast member when call update should receive updated Então esse aqui é o cenário feliz, teste. E vamos lá, deixa eu copiar esse carinha aqui.

**[00:58]** expected name, vamos colocar aqui, Vin Diesel vai ser o correto, var expected type ator. E aí a gente vai agora criar o nosso queridinho cast member, new member passando o nome vind errado e o tipo errado também, final var a actual member, beleza. A gente vai colocar aqui um assertions.not new, nosso querido actual member. E aí a gente vai fazer o mesmo esquema que a gente já fez para os outros testes.

**[01:48]** Então actual created at igual a actual member.get created at, final var e updated at pra gente poder comparar depois se essas datas modificaram pós update. Agora a gente vai actual member.update e a gente vai passar então expected name, expected type. Ok, agora deixa eu copiar os asserts aqui em cima e a gente vai corrigindo um a um. Então update, beleza. Actual member.

**[02:36]** Not new, ok, esse aqui não precisa, a gente já validou. Not new, né, pro IG, a gente também pode deixar esse cara aqui. Ok, equals name, equals type e agora a gente vai precisar de dois, de dois não né, de um equals que é o seguinte. Cadê? Actual created at igual a get created at e vamos precisar do assert true. E esses dois últimos a gente até pode já limá-los. Assert true do que? O querido get updated at, vamos utilizar a nossa variável antes.

**[03:22]** Então expect actual updated at is before o novo updated at. Perfeito. E é isso, como a gente já sabe que esse teste vai quebrar porque não temos o método update ainda, né, vamos implementar na próxima aula. Já vamos aproveitar e colocar aqui os cenários infelizes, né, então quais seriam eles? Esses aqui. Vamos trazer as validações pra cá. Exatamente aqui. Esses caras a gente move lá pra cima. Beleza. E aqui a gente vai simplesmente, na verdade, actual member ponto loop date.

**[04:13]** Beleza. E esses caras aqui a gente, é, vamos deixar. Ok, então vamos criar aqui com esse cara. Beleza. Vamos atualizar, ok, update. E a gente vai passar name should not be null, né, então a gente vai passar aqui um string nulo. Beleza, vamos agora só ajustar o nome, né, então given. Given a valid cast member when call update with invalid null name should receive notification.

**[05:01]** Legal, então validando já null name, agora vamos validar empty name. Então, esse cara aqui é um var, inspected name, uma string vazia, should not be empty. Ok, agora vamos validar então o nosso, opa, empty name, vamos validar o new type. Aqui agora o name a gente vai colocar Vin Diesel corretamente, no type a gente vai colocar nulo. Beleza, type should not be null.

**[05:48]** E por último vamos fazer o do nome também, só que agora validando o max length, né, igual fizemos aqui em cima. Deixa eu copiar isso aqui tudo. Cadê? Cadê o cara que eu copiei? Beleza, esse aqui vamos colocar aqui. Expected name, update, with empty name, with invalid empty name. Vamos só agora corrigir o nome pra ficar igual aquele lá em cima.

**[06:34]** Aqui ó. Beleza. With length more than 255. Legal. Então vamos rodar aqui os nossos testes, os testes vão quebrar porque a gente não implementou o nosso método update. Vamos dar uma revisada aqui ó. Então, given a valid cast member, when call update should receive update. Então, esse é o expected, esse é o expected type e esse é o name. Foi criado como diretor e com o nome Vind. Isso tá ok, isso tá ok, vai chamar o update. Então verifica aqui, not null get id. Ok. Esse cara inclusive a gente pode fazer o seguinte ó.

**[07:22]** Actual id, get id. E ao invés de ser um not null, a gente faz um equals né. Também é bem eficiente. Beleza. Given a valid cast member, when call update with invalid null name should receive notification. Null name, null name. Ok. Given a valid cast member, update with empty. Ok. Given with more than 255. Ok. Beleza. Given invalid null type. Type should not be null e a gente tá passando null type. Então é isso aí.

**[08:07]** Nossos testes estão quebrando. Na próxima aula vamos implementar o comportamento e o método update. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o castmember validator](../m16-entidade-cast-member/f330-m16-a05-implementando-o-castmember-validator.md) · [Implementando o comportamento de update do castmember](../m16-entidade-cast-member/f330-m16-a07-implementando-o-comportamento-de-update-do.md) →
