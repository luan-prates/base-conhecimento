---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 6
titulo: "Implementando o comportamento de ativar um genre"
duracao: "05:19"
status: transcrita
conteudo_id: 8642
video_id: "a80cf00a-35e2-4633-8580-0dafd2282b8c"
temas: []
---

# Implementando o comportamento de ativar um genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Testes do comportamento de ativar e desativar um genre](../m10-entidade-genre/f330-m10-a05-testes-do-comportamento-de-ativar-e-desativar-um.md) · [Testes do comportamento de update do genre](../m10-entidade-genre/f330-m10-a07-testes-do-comportamento-de-update-do-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada a gente criou o TDD, tanto do activate e do deactivate. Então na aula de hoje a gente vai implementar esses métodos, os dito cujos, aqui no nosso agregado de gênero. Então, bora lá! Primeiro a gente vai criar aqui, vamos até utilizar esse cara para criar o método deactivate no nosso agregado. Ele vai retornar um gênero mesmo, ele vai retornar uma instância dele mesmo. E vamos também criar aqui o activate dentro do nosso agregado, que também retorna um gênero e retorna ele mesmo. Legal, então agora vamos começar. O deactivate, que é desativar, a gente vai fazer o seguinte, if getDeletedAt igual ou igual a null, então se for um valor zerado, diz.deletedAt igual a instant.null.

**[01:03]** E é o seguinte, galera, é o seguinte, já deixa eu aproveitar e fazer uma parada com vocês que eu até havia me esquecido. Para este cenário a gente vai criar um métodozinho útil aqui no nosso domênio, a gente vai criar aqui um package métodozinho útil chamado InstantUtils, vamos converter esse InstantUtils para uma classe útil, a gente já aprendeu a fazer isso, converte ele para publicFinalClass para que ele não seja extensível e ainda assim a gente vai continuar criando um constructor privado para garantir que ninguém extende esse cara. E agora a gente vai criar um métodozinho estático útil, devolvendo um instant chamado null e retornando instant.null.truncated para chronoUnits.nano.micro.

**[02:16]** Por que eu estou fazendo isso? Porque algumas pessoas relataram que na máquina delas o instant.null está gerando uma data com precisão de até 9 casas, 9 casas, que é igual a nanoseconds. Só que se vocês lembrarem bem, lá no nosso MySQL, na nossa categoria JPA-Ent, a gente mapeou esse cara como um datetime 6, ou seja, 6 é a precisão. Por quê? Porque o MySQL só vai até 6, que é microseconds. E no meu computador, no meu macbook, ele também só vai até 6, mas tem computadores que vão até 9 já hoje em dia, mas no meu vai até 6 e por isso no meu passa os testes quando eu faço um teste integrado a um MySQL, por exemplo.

**[03:14]** Mas em alguns computadores pode não passar. E aí eu dei como sugestão, existem várias, vocês podem olhar depois a resposta que eu dei. Então, das duas que mais me agrada é essa, criar um instant.utils e usar este null, que já vai devolver um cara truncado. Então, eu vou até atualizar aqui em cima, instant.utils, deixa eu ver, instant.null, não tem mais nenhum deles, vamos usar o do instant.utils. Ele já devolve um cara truncado pra gente em microsegundos, então um cara que vai funcionar na quase 100% dos computadores. Inclusive, quando voltar do MySQL, ele também já vai estar no mesmo formato. Então, a gente não vai ter uma surpresa de eu crio com 9 casos, com nanoseconds, aí quando eu for para o MySQL, ele vai me devolver com microseconds e vai dar uma diferença nos asserts aí.

**[04:06]** Dessa forma, a gente garante isso, foi só um adendo. Voltando aqui para o principal, então, dis.act igual a falso, a gente está desativando, e dis.updatedAt igual a instant.utils.null. Então, novamente, é um nullzinho. Tô de bola! E aqui o activate? Bom, aqui é simples, dis.deletedAt igual a nulo, dis.active igual a true, e dis.updatedAt igual a instant.utils.null. Igual a instant.utils.null. Tô de bola! Vamos ver se os testes estão passando.

**[04:54]** Vamos rodar aqui, testezinho. Este passou, inactivate passou. Vamos rodar esse aqui agora. Tô de bola! Todos os nossos testes estão passando. Vamos rodar a classe inteira aqui de gênero. Excelente! Todos os testes passaram. Bom, na aula de hoje é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes do comportamento de ativar e desativar um genre](../m10-entidade-genre/f330-m10-a05-testes-do-comportamento-de-ativar-e-desativar-um.md) · [Testes do comportamento de update do genre](../m10-entidade-genre/f330-m10-a07-testes-do-comportamento-de-update-do-genre.md) →
