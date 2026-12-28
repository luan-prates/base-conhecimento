---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 13
titulo: "Teste em da validação se as categorias existem"
duracao: "10:26"
status: transcrita
conteudo_id: 9831
video_id: "4e06d20a-8b73-4dd7-88fc-d92266bb2c87"
temas: []
---

# Teste em da validação se as categorias existem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o relacionamento com categorias no useCase](../m16-videos-use-cases/f336-m16-a12-implementando-o-relacionamento-com-categorias-no.md) · [Implementando a validação do relacionamento com as categorias](../m16-videos-use-cases/f336-m16-a14-implementando-a-validacao-do-relacionamento-com.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai fazer a questão, escrever o teste, na verdade, ali, de quando a gente enviar o ID de categoria que não existe no banco de dados. Ele tem que me soltar um exception ali, avisando que é um ID que não existe, algo está errado ali. Ok? E é isso que a gente vai estar fazendo aqui, então. Vamos lá. Primeiro, só, vou pegar aqui, o vídeo tem bastante coisinhas aqui que a gente já não está usando. Vou dar um remove necessary references, né? Então, já removi tudo que estava. Vamos voltar aqui, beleza. Esse aqui é o da categoria. Ok. Create video, video categoria ID, né? E aí, a gente vai ter o create video trolls.

**[00:45]** Na verdade, bom, todos aqui, né, são os 7 do create video. Então, a gente não precisa, né? Posso usar só o trolls aqui. Trolls when category ID invalid. Category ID invalid. Ok? Como que a gente vai fazer isso, né? Como que a gente vai validar? Deixa eu copiar, colar. Lá no nosso repositório de categoria, a gente já fez, né, um get list IDs by IDs, se eu não me engano. A gente vai confirmar agora. Deixa eu só. Vou precisar de um outro no meu repositório aqui. Que é o de categorias. Então, i.

**[01:32]** Category Repository. Ok. E aí, aqui, Category Repository Mock, né? Category Repository Mock. E o nosso Repository Mock vai virar vídeo, né? Vídeo Repository Mock. Vídeo Repository Mock, Category Repository Mock. Ah, belezinha. E o nosso create video, né, ele vai acabar recebendo também, né, esse Category Repository Mock. A gente vai precisar fazer com que esse Category Repository Mock, ele faça um retorno ali fake pra gente, né? Então, vou ver aqui no Category Repository Mock. .setup Setup. Ok.

**[02:20]** E o método que a gente vai fazer o setup vai ser o get list, né, get IDs list by IDs. Que é aquele que eu passo a lista de IDs e ele me retorna, né, se aqueles IDs existem de fato. Então, aqui, get list IDs by IDs. E aqui eu preciso passar alguns carinhas pra ele, né? Primeiramente, eu passo a lista de IDs, né, que aqui eu já sei qual que será, né, depois do Translation Tool. Na verdade, aqui eu vou falar pra ele, qualquer lista de IDs que ele receber, a gente vai mocar o retorno. Então, qualquer lista de IDs, vai lá. it.izn Então, qualquer lista de IDs que você receber. it.izn aqui. Só ver qual que ele tava esperando mesmo.

**[03:07]** É um re-rejoin, né? Ah, na verdade, é uma lista de IDs menos um que ele espera, então. E vem list, né, de ID, qualquer lista aqui de ID. E um cancellation token, né? Então, a gente vai chamar o cancellation token. Na verdade, pode ser um it.izn, né? it.izn cancellation token. Qualquer cancellation token, né, com qualquer lista. Vou só quebrar esse cara aqui pra ficar mais fácil da gente ver. Ok, quebrei ele ali. Deixa eu só ver aqui, esse aqui é o do... é o do method, então, beleza.

**[03:55]** Esse daqui é o do mock. Até aqui, acho que ficou melhor, né? return async. Opa! Na verdade, tem que corrigir esse erro aqui, né, pra ele conseguir me retornar. Beleza! Então, agora aqui é o do return async. return async. E aí, o return async, ele vai me retornar uma lista, né? E essa lista vai ter somente quatro itens. O que que eu parei? Eu vou pegar a nossa lista, eu acabei fazendo ela aqui pra baixo, né? Vou ter que passar ela pra cima, então. Vamos lá. Dá pra ver se dá pra pegar o repositório. Ok. E aí aqui, eu vou retornar essa mesma lista, porém, sem um item, né? Eu vou vir aqui e dar um var removedItem.

**[04:43]** Vai ser igual, já que a gente fez cinco, né, eu vou pegar o segundo. Na verdade, o terceiro, né, que é o índice dois. Vai ser o que está na metade ali. Vai ser o que eu vou remover. Então aqui, o return async, eu vou fazer, esse cara vai me retornar, pode ser, ele vai ter um readOnly. Tá expandendo ele aí. Ok. Ele pode ser um... Vou pegar a nossa própria lista aqui, exemplo, categoria.exis. Exemplo, categoria.exis, ponto. FindAll. E eu vou buscar todos, né, que não são aquele item que eu quero remover, né? Então eu vou fazer aqui o x. X, diferente, né, do nosso removedItem.

**[05:38]** Que boa. Esse cara vai retornar um list, vamos só confirmar. Esperado que eu retorno um readOnlyList, né? Então eu vou dar um trueList. trueList.trueReadAsRegion. Ok. Então pronto aí o nosso mock, né? Ele vai fazer com que ele retorne já esse carinha aqui. Sem aquele cara, né, que a gente está excluindo, né? Acho que eu poderia dar um filter aqui também, né? FindAll vai ser o melhor mesmo. FindAll. Vou puxar todos, né, os que são diferentes do nosso removedItem. Vocês estão vendo se aquele já retornava uma lista? É que ele já retornava uma lista, né? Então eu precisaria dar um trueList de novo.

**[06:27]** Ok. Então ok, eu fiz o FindAll ali. Perfeito. Esse cara aqui, então, é o que ele vai retornar sem aquele carinha que a gente colocou para ser removido, né? Removed... Na verdade eu vou chamar esse cara diferente. RemovedCategoryId. Ok. Aí o useTheCase aqui vai chamar o nosso CategoryRepository.object. Já desse cara eu vou colocar ele por terceiro aqui. Na verdade segundo, né? Deixar os repositórios juntos. Segundo. Belezinha. E aí agora eu vou de fato, né, criar um input. Vou chamar esse cara. Porém é para ele me jogar um exception aqui, né? Não é para ele executar nada.

**[07:13]** Então eu vou criar aqui uma action. Sextion é isso, né? Boa. Belezinha. E o que eu espero? Eu espero que essa action... Choose. ChooseAsync, né? E qual é a exception? A gente tem um AggregateValidation. Vou só confirmar.

**[08:02]** É o RelatedAggregationException. RelatedAggregationException. Esse cara, né? WithMessage. E a mensagem que a gente retorna é a seguinte. Opa. Mas na verdade esse cara é assíncrono também, né? Então eu tenho que chamar o await. Vou fazer um teste. Se eu remover esse cara, ele não vai ter o await, mas eu posso remover esse cara. Acho que aqui ele vai conseguir pegar também. Vou fazer o teste, né? Porque o action vai acabar retornando a premise, né? E aí ele... Vamos ver. Ok, mas eu preciso descer o await aqui mesmo. Action shouldShowAsync. Beleza.

**[08:48]** E aí a mensagem tem que ser a seguinte, né? RelatedCategoryNotFound. NotFound. RelatedCategoryId. Or Ids. NotFound. E aí aqui eu coloco quais são as categorias que não foram encontradas, né? E aí eu passo o id daquele carinha. Opa. Na verdade é aqui dentro mesmo. Vai ser o removed. RemovedCategoryId. Ok.

**[09:36]** Coloco um ponto aqui no final. Bom, e é isso que eu espero, né? Eu espero que no CreateVideo agora a gente vai ter o repositório também do Category. Pra gente fazer essa validação. E eu espero que ele me retorne uma exception, né? Um RelatedAggregateException, né? Falando que o id de categoria relacionado que eu passei não foi encontrado, né? E aí ele me dá uma exception desse cara. E ele poderia vir aqui, na verdade, também vários ids, né? Mais de um. Vamos até fazer um segundo... É, na verdade depois a gente faz um segundo teste com essa questão de ter mais de um id. Beleza? Mas bom, nessa aula aqui era mais pra fazer esse teste aí, né? De quando ele não tiver um id de categoria, jogar exception. Na próxima aula a gente parte pra implementar e resolver esse teste.

**[10:21]** Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Valeu, abração.

---

← [Implementando o relacionamento com categorias no useCase](../m16-videos-use-cases/f336-m16-a12-implementando-o-relacionamento-com-categorias-no.md) · [Implementando a validação do relacionamento com as categorias](../m16-videos-use-cases/f336-m16-a14-implementando-a-validacao-do-relacionamento-com.md) →
