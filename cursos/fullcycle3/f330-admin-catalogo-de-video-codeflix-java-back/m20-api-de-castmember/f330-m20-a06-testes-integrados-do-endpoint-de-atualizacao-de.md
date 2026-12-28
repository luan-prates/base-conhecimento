---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 6
titulo: "Testes integrados do endpoint de atualização de castmember"
duracao: "07:25"
status: transcrita
conteudo_id: 9275
video_id: "0c9ffcb9-f95e-4cb1-b8bd-46d76c47379a"
temas: []
---

# Testes integrados do endpoint de atualização de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Implementando o endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a05-implementando-o-endpoint-de-get-de-castmember-por.md) · [Implementando o endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a07-implementando-o-endpoint-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, o teste integrado do nosso querido update. Perfeito? Então, bora lá. Vamos fazer o seguinte, eu vou trazer aqui esse cliente, porque ele vai ser bem parecido com ele. Então, eu vou trazer ele aqui pra baixo e vou renomear. Legal, então aqui a gente já está com o name, com o type, com o identificador dele que será retornado.

**[00:49]** Ok, só que esse identificador a gente não vai precisar mocair dessa forma. Por quê? Porque a gente vai criar de fato um cast member aqui. A gente vai precisar dele. Então, vamos criar finalvar amember. Vamos criar esse cara e aí o expected id vai ser amember.getid de fato. Aqui a gente tem o nosso comando create, mas não é mais create, é update cast member request. E aí aqui é update cast member return update cast member output do expected id aqui. Só que ele ainda não tem o construtor, o factory method que só recebe um cast member id.

**[01:45]** Então, a gente vai criar aqui o unid.getvalve e aqui ao invés de a gente chamar tudo isso, a gente vai chamar from e só passando esse cara. Beleza, então já estamos mocando aqui o nosso update. Aqui não vai ser mais post, aqui vai ser put e para a url aqui. Então, expected id.getvalue. Vamos escrever o comando aqui no conteúdo da requisição. Vamos performar a request e printar. Beleza, no retorno a gente espera que seja um is ok. Location cast member, na verdade aqui no create não tem location.

**[02:38]** A gente espera que retorne de fato uma string com content type application.json e a gente espera que retorne de fato o id. Depois a gente vai verificar o update aqui, porque a gente tem que verificar um outro cara que é o identificador. Expected id.getvalue é igual ao actualcomand.id. Bacana. Agora a gente vai fazer o mesmo cenário, mas o cenário infeliz, muito parecido com esse aqui. Vamos copiar também, vamos levar lá para baixo.

**[03:24]** Então, given an invalid name when calls update cast member should return a notification. Então, aqui apenas pela semântica a gente está colocando o nome nulo. Então, aqui vai ser update cast member request e aqui vai ser update cast member use case retornando uma notification exception. Aqui vai ser put e deixa eu criar um cast member aqui. Para criar o cast member eu preciso aqui do nome, então vim de, vamos simular um typo e vamos simular um cast member type errado, então director.

**[04:18]** Agora aqui que a gente precisa colocar o identificador, o qual a gente vai fazer o put, qual recurso estamos atualizando. Content type, content, ok. Vai performar e aí ele vai retornar um is unprocessable com os erros aqui igual comentado. E aqui a gente vai ter um terceiro cara que é expected identifier.getValue equals o que vem aqui de identificador. E esse cara é um update cast member. Perfeito, então, bacana, esse cara já está compliance também, já está funcionando bonitinho.

**[05:03]** Agora, vamos fazer o último cenário de erro aqui, que é o cenário do not found, given an invalid id, invalid id when calls update cast member should return not found. Então nesse a gente não vai ter um cast member criado previamente, a gente vai gerar um identificador aleatório, cast member id. Esse cara aqui até vai ser um real, então vamos usar o fixture.name e aí deixa eu trazer a mensagem de erro aqui.

**[05:52]** Aqui ó, esse cara. Trazer a mensagem de erro correta aqui, e aí aqui ao invés de ser um notification exception vai ser um not found exception with cast member e expected id. Perfeito, então, esse cara, e aí aqui vai ser message, deixa eu colocar aqui embaixo, message, essa mensagem de erro aqui, beleza. Aqui vai ser is not found, que é o status code do not found que o cast member lança.

**[06:37]** Vamos só ver aqui, realmente, é, ele lança aqui. A mensagem de erro é uma mensagem diferente, na verdade a mensagem de erro é essa aqui. Vamos atualizar, então. Could not update cast member 123, é isso, vamos verificar aqui, cast member formatted, é, recebeu id. Beleza, então, vamos usar aqui todos os nossos testes de praxe para mostrar que todos estão quebrando e que estamos no primeiro passo do TDD, realmente nem compilou, a gente tem que criar esse cara, e nas próximas aulas a gente vai fazer esse teste passar. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a05-implementando-o-endpoint-de-get-de-castmember-por.md) · [Implementando o endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a07-implementando-o-endpoint-de-atualizacao-de.md) →
