---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 6
titulo: "TDD e usecase de listar o cast member pelo id parte 2"
duracao: "08:04"
status: transcrita
conteudo_id: 8069
video_id: "aff61d53-bb0e-4fa4-b86b-1ab448dc33ba"
temas: []
---

# TDD e usecase de listar o cast member pelo id parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD e usecase de listar o cast member pelo id](../m16-use-cases-cast-members/f338-m16-a05-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) · [TDD e usecase de listar os cast members](../m16-use-cases-cast-members/f338-m16-a07-tdd-e-usecase-de-listar-os-cast-members.md) →

## Transcrição

**[00:00]** Continuando, então o que nós temos que fazer agora? Aqui no execute eu tenho que falar que eu tenho o nosso gqo de entrada e o de saída. Então, eu vou definir aqui no próprio teste, onde a gente vai mocar o nosso gqo de entrada. Então, o nosso moque, input de gqo, vai receber mocker, mocks, esse gqo de entrada, eu vou chamar ele de testmember, input de gqo. Só ver como é que eu vou colocar o nome dos outros, para a gente seguir a nomenclatura, seguir certinho os padrões.

**[00:45]** gqo, então eu tenho aqui o de general, list, cordão de list, list, general. A gente tem aqui o genérico, general, input de gqo, perfeito. Então eu vou criar esse mesmo padrão, testmember, input de gqo. É isso. Aí nele, a gente passa o id, que no caso o id aqui nosso vai ser o id inteiro lá em cima. Então eu quero que list para mim, um testmember, cujo id seja esse que a gente está tocando aqui. Então agora eu passo aqui o nosso gqo, então vem aqui, acho que eu vou definir também o nome desse teste de gqo. Esse gqo aqui vai ficar dentro de use, core, use case, dentro de gqo, dentro de gqo a gente vai ter o nosso testmember, ele vai ficar aqui dentro de testmember, input de gqo.

**[01:48]** Agora vamos criar esse nosso gqo, vai cá dentro de testmember, o nome de testmember, input de gqo. Vou pedir um outro, testmember, input de gqo. Ele vai ter apenas o id, eu ainda vou deixá-lo como opcional, sempre lembra de deixar como público. E está pronto, nosso testmember, input de gqo, perfeito.

**[02:33]** Agora vem aqui no nosso use case e injeto ele, testmember, input de gqo. E eu já vou fazer aqui o meu teste, falar aqui se o response desse use case tem que ser, lembrando que eu não estou roubando os testes aqui, mas você pode ir roubando. Ele está sendo um instance, então eu faço um assert instance of, o que é esperado? É esperado que seja um testmember, output de gqo. Bom, com isso então eu estou garantindo, obrigando que o retorno seja esticado.

**[03:29]** Já defini ele aqui, vou importar ele. Já vamos definir nossa saída. Vamos para o shift s, testmember, output de gqo. Na saída a gente vai ter uma saída bem semelhante a essa daqui. O retorno id, o name, o tipo e o created, perfeito. Então agora vem aqui e falo que a saída desse cara aqui tem que ser um tipo, testmember, output de gqo.

**[04:19]** Agora o output. Puxa, eu coloquei o nome da frase errada? Acho que sim. Lembrando que eu não estou importando aqui. Então vem aqui dentro de gqo, aqui o nosso de testmember input, os dois estão com o nome de input. Por isso que eu não estou importando. Output. Agora sim. Perfeito. Agora sim. Isso eu vou dar o teste, obviamente não vai passar, porque aqui a gente já tem aquelas verificações, antes de verificar realmente o nosso findById.

**[05:10]** Então deixa eu já fazer isso. Ainda dá tempo? Então, já para passar, eu chamo a repositor, tem que chamar o findById, nosso teste obriga a passar isso. Eu preciso passar o id, que é justamente o testmember id, que vem aqui do nosso input de gqo. Então faço input id. Vou colocar aqui o nome do parâmetro, que é testmember, mas não precisa passar o parâmetro, vai ficar tranquilo. E ele vai me retornar um testmember. Beleza? E agora a gente faz a nossa saída. Então retorno um new testmember output gqo.

**[06:01]** E aqui eu retorno o id, pego o nosso testmember id, vou retornar aqui o name, aí eu pego o nosso testmember name. Temos o type, esse type aqui é inteiro, então eu pego o testmember type, lembrando que esse type aqui é um enum, depois a gente verifica isso. E por último, o queryValue, que a gente pega o nosso testmember. E já lembrei de um teste que a gente fez aqui, que fudeu nessa tarpa, esse id aqui, não estou utilizando ele.

**[06:53]** Então não preciso. Apesar que eu vou usar ele aqui. Ele já fez o retorno id com o string. Eu posso falar até que eu vou render o return dele. Nosso teste está bem semelhante àquilo que a gente já fez. Agora só essa questão do type aqui que a gente tem que verificar. Tanto é que se eu rodar aqui, vai dar um erro justamente no type. Ainda está dando erro aqui no nosso gqo de saída, no construtor, argumentos, enfim. É justamente o tipo aqui.

**[07:39]** Precisamos de um tipo type, ou seja, o tipo é um inteiro, mas a gente está passando um enum. É por causa daqui. E para pegar o value aqui do enum é muito simples. Basta simplesmente fazer um value. Só isso e nada mais. Volta aqui, roda os testes de novo e voilá, passou.

---

← [TDD e usecase de listar o cast member pelo id](../m16-use-cases-cast-members/f338-m16-a05-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) · [TDD e usecase de listar os cast members](../m16-use-cases-cast-members/f338-m16-a07-tdd-e-usecase-de-listar-os-cast-members.md) →
