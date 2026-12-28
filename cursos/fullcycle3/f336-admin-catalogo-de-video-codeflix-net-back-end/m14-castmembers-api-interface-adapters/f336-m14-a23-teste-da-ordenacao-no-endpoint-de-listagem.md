---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 23
titulo: "Teste da ordenação no endpoint de listagem"
duracao: "09:53"
status: transcrita
conteudo_id: 9177
video_id: "2e5dbf99-79e0-48c9-899a-d5e70763ffeb"
temas: []
---

# Teste da ordenação no endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Ajuste para a busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a22-ajuste-para-a-busca-textual-no-endpoint-de.md) · [Ajustes para ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a24-ajustes-para-ordenacao-no-endpoint-de-listagem.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento aí, né? E a gente já fez a parte da paginação, também fiz a parte da busca pessoal, e agora a gente parte pra parte da ordenação, beleza? Então, vamos lá. A gente vai pegar novamente... eu vou duplicar primeiro esse carinha aqui que a gente fez. Cadê? Opa! Na verdade lá no teste, né? Tô aqui no controller, realmente no controller não vai ter. Só ver, aqui teve um ali marcado com um x, mas tá tudo passando. Ah tá, tava só no cache, né? Agora já apareceu certinho. Então, eu vou copiar esse cara aqui mesmo, dá pra gente usar ele. Beleza.

**[00:45]** E vou colar ele aqui embaixo. E esse cara vai ser a ordenação, né? Então eu vou testar o ordering aqui. Ordering. Beleza. Ordering. E aí aqui, o que eu farei? Eu vou lá no nosso teste, né? De... Aqui, o nosso teste de integração, e vou ver aqui como que a gente fez a ordem, né? A ordem foi desse jeito aqui. Beleza, vou pegar esse cara. Vou pegar os parâmetros, pegar os parâmetros que eu recebo aqui. Também vou pegar essa parte aqui que o clono ali está ordenado, né? Essa parte aqui que é importante. Na verdade, essa parte inteira aqui. E vamos lá então, vamos ver como que a gente vai fazer isso aqui.

**[01:32]** ListCategories. Paneis não. ListCacheMembersAPITest. Esse cara aqui. Beleza? Nossa, aqui ficou bem longe. Deixa eu ver se ali na parte de cima tá assim também. Não, tá bonito. Bom, beleza? Então esse cara que vai ser a ordenação, a gente vai colocar, né? Pra ele receber aqueles parâmetros que a gente copiou ali. Vou tirar aqui, botar os parâmetros que a gente copiou. Beleza. Aqui os parâmetros também, tem que bater, ele vai receber aqueles que a gente pegou lá. Também aqui, que é somente dois, né? Order, Buy e Order. Beleza. Aqui, na verdade, eu não vou ter mais esse cara. No fim, eu vou apenas gerar aqui, eu vou vir aqui e gerar uma lista com 10 itens, né? Então aqui eu não preciso do BuyNames, só gerar a lista mesmo.

**[02:19]** Vamos ver, belezinha. Aí eu vou salvar essa lista. E ok. E aqui, então, eu não preciso mais me preocupar muito com Page, com PerPage, nem com Search. Eu só vou me preocupar com Order. Ah, não é Order, né? É Sort. Sort, e o Sort... Só confirmar aqui, o Sort é... É o Sort e o Direction, né? Sort, então, é qual o item, né? Order, Buy. E aí, novamente, a gente faz aquele Order. Vou vir aqui. Var SearchOrder igual a... Order igual a Ask.

**[03:09]** Ask. Se for igual a Ask, meu Order vai ser o nosso SearchOrder.Ask. Caso contrário, vai ser SearchOrder.Ask. Opa, é Ask. Beleza. Belezinha, então, acho que deu certo, né? Beleza, então aqui eu passo o SearchOrder também, né? Eu tenho o Sort e o Direction, que vai ser esse cara, SearchOrder. Beleza. Bom, o SearchOrder tá aqui, então. Vamos vir aqui pra baixo. Então, ele vai buscar o ordenado, né? E aqui pra baixo eu verifico se realmente tá tudo batendo, né? Aqui eu posso verificar, poxa, vai ser a página 1, por...

**[03:55]** Aqui vai ser o Default, não precisa nem verificar quantos por página, né? O Total, bom, eu só tô trabalhando na ordenação. Então, o Total sim a gente vai bater com o Examples. Então, vai ser o Examples.Count. E aqui também eu tenho o Beira, que ele vai retornar. Tem que bater no fim com... Na verdade aqui eu nem preciso, né? Na verdade vai retornar tudo. Então, tem que bater com Examples.Count também. Examples.Count. Vai retornar tudo, então. Ok. E aqui é aquela última parte que a gente copiou, né? Vou pegar aqui.

**[04:41]** Que é o OrderedList, vai ser igual ao Fixture, né? CloneListOrdered, Examples, OrderBy, SearchOrder. E aí ele vai clonar a listagem, né? E aí no Output, em vez de ser Items, eu tenho OutputData. E aí eu pego o item daquele índice e tenho que bater com... Nosso OrderedList aqui. O que ele está reclamando aqui? OrderedList is not null here. Ok, realmente, né? Não era para ser null aqui mesmo. Ah, acho que eu tenho que trazer o link aqui, será? Não precisaria, né? É, não precisaria do método count.

**[05:26]** Esse índice aqui eu posso substituir por var, né? Acho que é isso que ele está reclamando aqui. E ok, aí eu não precisaria de escada de cima, né? Eu verifico se a ordem está batendo pelo carinha de baixo. Ok. Eu posso usar o shouldBeEquivalent, porque aí vai ser os índices exatamente iguais. Ah, ele está reclamando aqui do Output, o quê? Posso pôr o NULL. Bom... Vou falar que não é NULL, mas aí qualquer coisa vai dar erro, vai dar EXCEPTION. E aí a gente pega. Será que aqui também tem que...? Mas boa. Então vamos lá, vamos rodar esse teste aqui para ver se... O que vai acontecer aqui, né? Com certeza ele não está ordenando, né? Vai acabar dando erro aí no teste. Mas vamos lá.

**[06:12]** TestExplorer... Ordering... São sete testes que eu fiz. Vamos lá. Bom, está rodando. Vamos ver. O primeiro não ordena por nada. O segundo ordena pelo createdAt, depois ordena pelo id, e depois ordena pelo name. Aí a gente não precisou ordenar pelo type, né? Não fez muito sentido ali, mas enfim. Se precisasse era fácil fazer aí também, era só estender esse carinha. Ok, rolando. Deu ruim, deu ruim.

**[07:00]** Pelo menos um tem que passar, eu acho que é o da ordem default. Puxa, nenhum da ordem default não passou. Que é esse aqui, né? Era para esse aqui ter passado, mas eu acho que ele não está nem... nem ordenando pela ordem default, não. Vamos ver o que ele falou. ExpectedPropertyOutputEquatedToButFound Ah, esse aqui eu acho que... vai ser melhor a gente não verificar assim, porque a data pode dar uma ligeira diferença. Então vamos, na verdade, fazer item a item aqui. DataI.id should be orderedItemTal.id Ok.

**[07:55]** Ele está reclamando aqui, perfeito. Opa, na verdade, vamos ver se o Copilot vai ser espertinho aqui para a gente. Output. Beleza. Ida. I.name Só confirmar o name e o type? should be E aí a gente pega esse cara também e o name. Name, ok. E o type também, só para fechar? Type.

**[08:42]** E aqui também type. Type. Bom, acho que aqui... Beleza. Vamos então testar novamente. Pelo menos esse primeiro aqui é para dar certo. E o recente é para dar erro. Mas o primeiro que eu não estou ordenando por nada e deixando a ordem ascendente, é o default que ele faz. Então esse pelo menos é para passar. O recente é ok. O recente vai dar erro, porque eu não estou ordenando por eles. Na verdade, o default eu acho que ordena por name. Então provavelmente dois carinhas aí vão passar certinho. O recente vai dar erro. Beleza? Mas vamos lá. Vamos ver. Beleza, por name deu errado.

**[09:27]** Deu errado. Um ali deu certo. E deu certo. Ó, dois deram certo, né? Beleza. E os outros deram errado. Então, perfeito. Bom, para essa aula que era para fazer o teste mesmo, para a gente fazer o teste para dar ruim, na próxima aula a gente faz o ajuste para dar certinho. Beleza? Então, muito obrigado por estar comigo e até a próxima aula. Valeu, abração.

---

← [Ajuste para a busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a22-ajuste-para-a-busca-textual-no-endpoint-de.md) · [Ajustes para ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a24-ajustes-para-ordenacao-no-endpoint-de-listagem.md) →
