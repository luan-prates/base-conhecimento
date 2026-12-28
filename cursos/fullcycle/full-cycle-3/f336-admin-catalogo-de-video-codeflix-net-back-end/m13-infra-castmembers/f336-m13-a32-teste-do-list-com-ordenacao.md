---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 32
titulo: "Teste do List com ordenação"
duracao: "07:48"
status: transcrita
conteudo_id: 9032
video_id: "2b409470-2e01-4bca-ab34-9e689599e582"
temas: []
---

# Teste do List com ordenação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do List com busca textual](../m13-infra-castmembers/f336-m13-a31-teste-do-list-com-busca-textual.md) · [Introdução ao capítulo](../m14-castmembers-api-interface-adapters/f336-m14-a01-introducao-ao-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento, né, e fazer a última parte aí da nossa listagem, que é a parte da ordenação. Eu vou copiar esse cara aqui, mas a gente não vai aproveitar quase nada dele. Acho que, na verdade, eu vou copiar esse cara aqui de cima, né, a gente vai conseguir aproveitar mais coisas dele. Eu vou chamar esse cara de ordering, né, é a ordenação que eu estou testando. Inclusive, esse de cima aqui não era a paginação, mas não, né, eu deixei a paginação. Não, ah, é que eu copiei o outro, né. Ok. Então, esse aqui eu estou testando a ordenação, a ordering dele. Ok, ordering. Ele vai continuar sendo um theory. E, bom, só que ele vai mudar aqui, né, eu novamente vou pegar aqui um exemplo desse carinha. Então, vamos lá. Na verdade, esse aqui é a fixture, cache member, update, acho que eu fechei, né, vou pegar lá no repositório, cache member, repositório, teste.

**[01:00]** Ok. Vou pegar aqui o exemplo do nosso ordered search aqui. Beleza? Vou pegar esses caras aqui, pegar também os parâmetros que eu recebo. E aí, só dando uma recapitulada como o que a gente fez lá, né, a gente tirou uma lista aqui e a gente tinha um método de ordenação. Se você vir aqui embaixo, a gente deu ordered list e deu um clone list ordered. Então, é isso que a gente vai fazer, né, passando aqui exatamente igual, o order by e o input order. Então, bora tentar aqui no nosso cache member test. Beleza, a gente já tem o ordering aqui. Vamos substituir, né, pelos carinhas que a gente criou, que a gente copiou, na verdade, ali. Ok. São só a ordenação, né. Aqui, então, a gente passa o que a gente vai receber, que é o order by e o order. Beleza? Vamos lá. O order by aqui, né, é a opção que eu vou ordenar. Então, aqui a gente já sabe que o page aqui, a gente não precisa se preocupar, pode ser um, por page pode ser vinte. O search não vai ter. Aí o sort, esse sort é, na verdade, o nosso order by.

**[02:04]** Order by. Ok? E o nosso search order aqui, ele vai depender, né, do que a gente pode fazer, então. Pode vir aqui, fazer um var, search order, é isso aqui mesmo. Var, na verdade, search order vai ser igual a order to lower. Se for ask, eu pego um search order ask, e se for desk, né, pego, ou do contrário, eu pego um search order desk. Então, é exatamente isso aqui. Compare, a gente está ficando cada vez melhor. Bom, e aqui, claro, eu coloco a nossa ordenação que a gente recebeu. Beleza, então, eu já tenho aqui, só que eu vou tirar aqui, só para ficar um pouquinho mais separado. Vou jogar esse cara para cima, deixar o user case de input dele aqui junto. Items, né, should have count. Aí aqui, items should have count, eu posso passar um 10 aqui, né, e aqui eu não vou trazer todos, então, ele pode ter o tamanho do example.count.

**[03:10]** Total, total também, enfim, estou trazendo todos, vai bater também, o example.count. Beleza. O page, should be input page, está certinho, per page, per page. E o items aqui é onde a gente vai precisar trabalhar Eu vou comentar esse cara por enquanto. Como que vai ser aqui, né? O que eu vou fazer? O output per page vai continuar, eu preciso fazer um clone dos itens, né, ordenado. Então, var, ArdorizedList vai ser igual a nossa fixer.

**[03:58]** fixer, vamos lá. CloneListOrdered, ok. Primeiramente a lista, né, então, a gente já tem ali a nossa examples, exemplos, belezinha. Depois, ArdorBy, a gente já tem o ArdorBy, que é o parâmetro, ArdorBy, Depois do ArdorBy, a gente tem o Ardor, né, que a gente pegou aqui, que é o nosso searchArdor, ok, searchArdor. Vou quebrar aqui só pra ficar um pouquinho mais vertical, né, mais fácil de ler, mas só por causa da aula mesmo, né, dependendo aí de como você faz na sua tela. Conselho deixar a linha, porque aí ela ainda vai ficar na tela, né, ainda não vai ser difícil de ler, mas ok, peguei o ArdorizedList. Então, agora eu vou fazer um forEach no ArdorizedList, ou nem isso, né, eu faço um for, opa, ele já ia fazer aqui o meu, vamos ver de novo, então, for, vamos deixar ele preencher.

**[05:00]** Ok, for i igual a zero, né, i menor que o length, só que aí é o nosso ArdorizedListLength, ArdorizedListLength, acho que é a count, na verdade, né, ArdorizedListCount, beleza, e aí, né, i mais mais, beleza, então, vou passar item a item, e o item das duas listas tem que bater, na verdade, as duas listas tem que ter o mesmo tamanho, é, o tamanho também sempre vai ter, então, não precisa me preocupar tanto. Aí, o que eu vou fazer aqui, na verdade, deixa eu comentar isso pra galera, vou pegar só esse carinha aqui, e, na verdade, o nosso exampleItem, ele vai ter o examples, na verdade, não o examples, né, o nosso ArdorizedList aqui, então, aqui eu tenho que pegar o OutputItems, e esse aqui nem é o exampleItems, na verdade, eu posso já fazer, então, Output.Items, e, né, should be equivalent to ArdorizedList, e, né, garantir que estão na mesma posição.

**[06:23]** Só apagar essa galera aqui, apagar esse cara aqui também, ok, então, agora, nossa ordenação também é pra tá rolando, belezinha, vamos aqui no teste, vamos ver se já aparece ela, aqui o teste da ordenação, e vamos andar, pra ver se tá passando aí, se tá tudo certinho, né, se realmente tá passando, se tá passando, a gente não precisa implementar, porque a gente já implementou tudo ali no UseCade, a gente implementou fazendo os testes unitários, agora a gente passa fazendo o teste de integração aí, beleza, opa, aí, perfeito, todos passaram aqui, deixa eu só puxar esse cara aqui, vamos rodar todos, só pra ver se realmente tá tudo ok, perfeito, todo mundo passando, então, sendo assim, a gente encerra aí, né, os nossos UseCades, que a gente precisava testar, o teste integrado do UseCade, e também o teste integrado do nosso repositório, e também a gente pegou ali e implementou o repositório, e agora, nas próximas aulas, a gente parte, então, pra parte da API, que ainda ali na interface adapters, mas lá focado no controller, seguindo o TDD, beleza, bom, muito obrigado por estar comigo mais uma aula, e até a próxima, abração, valeu!

---

← [Teste do List com busca textual](../m13-infra-castmembers/f336-m13-a31-teste-do-list-com-busca-textual.md) · [Introdução ao capítulo](../m14-castmembers-api-interface-adapters/f336-m14-a01-introducao-ao-capitulo.md) →
