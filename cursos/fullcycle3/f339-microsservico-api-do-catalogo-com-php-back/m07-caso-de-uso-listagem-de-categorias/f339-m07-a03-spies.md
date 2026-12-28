---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Caso de uso listagem de categorias"
aula: 3
titulo: "Spies"
duracao: "03:43"
status: transcrita
conteudo_id: 10969
video_id: "f924a5e8-2a90-4257-b87f-344b78e40f53"
temas: []
---

# Spies

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Caso de uso listagem de categorias](f339-m07-caso-de-uso-listagem-de-categorias.md)

← [Forcando o pattern dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a02-forcando-o-pattern-dto-com-tdd.md) · [Validar retorno do dto](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a04-validar-retorno-do-dto.md) →

## Transcrição

**[00:00]** Bom, agora a gente já pode partir para a nossa próxima etapa de verificação para garantir que o nosso user case, ele vai chamar o nosso repositório e chamar o método findAll e não qualquer outro método que tenha, eventualmente, nessa nossa interface. Então vamos fazer aqui o nosso space, bem fácil fazer isso, posso passar um time, vou falar, eu tenho que chamar o método findAll, pelo menos uma vez, podia fazer o once, vai chamar uma única vez, dá na mesma, eu vou falar assim, ele tem que passar para lá o filter, aliás, depois eu faço esse filter cache, fica melhor, depois a gente verifica que ele está retornando e tudo mais, vou deixar assim, só para garantir que chamou uma vez, se eu rodo agora, vai falhar, obviamente, porque não chamou, olha, já falhou, é importante também você ir lendo essas mensagens e ir familiarizando com elas, então, o que a gente faz agora?

**[00:59]** Fazer passar, então eu tenho que fazer aqui o nosso metaseq, ele tem que chamar o nosso método, ou seja, o repositório, chamar o método findAll, não o findOn ou qualquer outro método que tenha lá, aqui eu vou passar qualquer coisa, veja que está errada a implementação, mas já vai passar para aquele space que a gente fez, já passou, agora eu vou garantir que realmente está passando o valor correto, o nosso filter do nosso input, agora eu faço aqui um if, verifico que realmente está passando o nosso input show e o filter, se eu rodo agora já vai falhar, opa, ele deixou passar, porque aqui está vazio, vou falar qualquer coisa aqui, um a, b e c, e lá também passei vazio, então ele entendeu que era a mesma coisa, veja só, já não passou, então aqui agora eu tenho que passar o nosso input filter, isso aqui agora já vai fazer passar, e passar da forma correta, beleza, e o retorno, o retorno que mais é para eu testar depois outras coisas, então o retorno por enquanto, aí eu podia até passar aqui um stub, um retorno de stub com algumas coisas, eu vou pegar aqui, posso até pegar um método de fora para começar a gente a organizar isso, criar um método para fazer isso, uma funçãozinha, mas vou retornar aqui mesmo, criar uma nova categoria, que eu posso criar uma categoria sem problema algum, como eu disse, podia trabalhar com um stub, um new, categore, eu vou passar um name, teste, acho que eu não tenho informação

**[02:46]** sobre esse pegar de categoria e isso, deixa eu importar a nossa categoria aqui, se a nossa categoria está dentro de use, core, domain, entities, categoria, beleza, deixa eu pegar esse cara aqui só para ver o que eu preciso dele, eu sou obrigado a passar apenas o nome, só isso, o resto eu consigo trabalhar de forma dinâmica, vamos criar uma categoria só para retornar aqui o p, a gente pode retornar vários, beleza, vamos lá daqui, não vai mudar nada, a diferença é que agora eu tenho algo para me testar depois esse output, porque aí depois eu consigo verificar o nosso GTO de saída, se ele realmente está retornando os dados em vales, por enquanto está retornando dados em vales, retornando simplesmente uma instância do nosso GTO, é isso que nada mais, é isso que a gente vai verificar na nossa próxima aula.

---

← [Forcando o pattern dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a02-forcando-o-pattern-dto-com-tdd.md) · [Validar retorno do dto](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a04-validar-retorno-do-dto.md) →
