---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 18
titulo: "Teste de busca ordenada"
duracao: "12:07"
status: transcrita
conteudo_id: 8976
video_id: "97d73dbb-3da3-4896-b2b7-78be3c6565a4"
temas: []
---

# Teste de busca ordenada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando a busca textual](../m13-infra-castmembers/f336-m13-a17-implementando-a-busca-textual.md) · [Implementando a busca ordenada](../m13-infra-castmembers/f336-m13-a19-implementando-a-busca-ordenada.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula a gente vai dar prosseguimento, né? Na última aula aí a gente fez a nossa busca filtrando por nomes e agora a gente vai partir para a busca ordenada. Beleza? Eu vou pegar aqui, eu vou copiar esse carinha, apesar que vai ser um pouco diferente, né? Então, Ctrl-C, Ctrl-V aqui. Ok, copiei ele. E aqui eu vou chamar de Ordered Search. Ordered Search, ok? Peguei esse cara, colar aqui também. E bom, novamente a gente vai pegar uma base ali, que a gente fez no categoria, por exemplo. Vou vir aqui, né?

**[00:46]** Vou lá no nosso Ordered Search. Ordered Search Returns Empty, Search Ordered. Deixa eu só ajeitar aqui o tamanho da tela. Ok. Bom, perfeito, então. O Ordered Search, a gente pegou esses parâmetros aqui, a gente vai copiar igual. A ordenação. Na verdade, depois a gente altera ali, né? Porque tem alguns exemplos aqui que talvez a gente não tenha no nosso Cache Member. Mas vamos lá. Pegar esses parâmetros aqui. Colar o que a gente trouxe. Beleza. E também os parâmetros aqui, né? Vamos substituí-los.

**[01:31]** Substituí-los por Order By e Order, apenas esses carinhas. Ok. Bom, se a gente vir aqui no nosso categoria, né? O que a gente fez foi gerar, randomicamente mesmo. Mas aí a gente tem aqui um carinha que ele gera a lista. Ordenada, né? Onde a gente, aqui. Clone Categories with Orders. A gente vai fazer um clone Cache Member with Orders lá na nossa fixture do Cache Member, né? Ok. Então, vou copiar aqui só pra ser com base. Vou novamente lá na nossa fixture. Ela tá aqui. E esse cara vai ser bem específico, né? Desse repositório.

**[02:17]** Então, realmente vai ficar aqui. Vamos lá. Vai ser esse carinha aqui que eu quero, né? Um Clone Categories with Orders. Vai ser um Pub que vai me retornar uma lista mesmo. Um List. Com os nossos Cache Members, né? Cache Member. Acho que eu vou ter que pôr o Domain Ancestor. Domain Ancestor. Conto Cache Member. Isso. Ele já baixou aqui. Beleza. E aqui, eu recebo uma lista também de Cache Member, né? Que é a lista que eu vou ordenar. List. Ok. Então, agora.

**[03:02]** Partiu pela ordenação. Vamos novamente aqui pegar uma Category. Vou pôr esse cara aqui. Vamos aqui no Cache Member Repository Test. Na verdade, na nossa Fixture. Vou pegar esse cara aqui só para ver. List Clone igual a Category List. Na verdade, aqui eu só chamo de List, sabe? List. Vai que é um Cache Member. Ok. Cache Member. Vamos colar esse carinha aqui. Order Enumerable vai ser igual, né? O nosso Order By. Ah, o Order By também tem que vir. String.

**[03:50]** Order By. E o nosso Order. Nosso Order, ele é... Deixa eu só ver aqui. O Order é um Search Order, né? Ok. Vou colocar igual aqui. Quebrar esse carinha só para ficar mais vertical. Na verdade, aqui eu quebrei demais. Vai voltar. Beleza. Dá para ver o Search Order do nosso domínio também. Que belezinha, né? Aqui na verdade eu fiz errado, né? Aqui. Ok. A lista, né?

**[04:35]** Qual que a gente vai ordenar e o Order. Beleza. List Clone aqui. Order Enumerable. Eu vou... A pauta da ordenação, esse vai ser o resultado. Vou pegar o Order By, Tile Order, né? E a ordem que eu vou passar. Name, ID ou Create Id. É isso também que a gente vai ordenar por aqui. Então, Name. Ok, se for Name... Se for Name aqui, eu estou buscando pelo x.name, né? Beleza. Name aqui decrescente também. Acho até que dá para a gente aproveitar esse carinha todo aqui. Nem vai precisar alterar ele não. Beleza. Então, o que a gente faz aqui, né? Ok. Vou aproveitar esse carinha. Vamos lá no nosso método de teste.

**[05:24]** Já não vou precisar criar com esses nomes. Porque não me preocupo agora com a busca textual. Então, eu vou aqui só... Get Example Cache Memories. Acho que é isso aqui, né? Get Example Cache Memories List. Eu faço aqui. Eu quero listar uns 15 itens. Ok. Na verdade, eu vou fazer menos, né? Fazer para a questão aí não processar tanto, né? 5. Se eu ordenar 5 corretamente, já está de bom tamanho, né? E aí o processamento diminui um pouco. Arrange Context. Fixed or Created Context. Ok. Adicione esses 5. Salve esse carinha, né? Comida e associação para a nossa persistência. Pega o repositório. Até aqui tudo certo. Ok. Don't Search.

**[06:09]** E aí nesse Search, aqui eu posso manter a página vai ser a 1. Por página eu quero 10 para pegar todos aí. Search. Não vai ter nada. O nosso Order By aqui... Acho que ficou um pouquinho errado, né? Deixa eu só corrigir essa verba. Esse carinha está aparecendo no lugar errado aqui. Está esquisito. Vou apagar aqui novamente só para preencher. Porque eu acho que o ReSharper até... Eu acho que no teu ele ainda vai ter aparecido, né? É porque eu estou com o ReSharper aqui. Mas a página será a página 1. O número de itens que eu quero pegar vai ser 10. Logo na sequência, Search. Não vai ter busca por nada.

**[06:54]** Order By. Aqui a gente pode trazer o Order By que veio ali de cima. Order By. Ok. Order aqui não é Ask, né? Na verdade veio o Order ali de cima também. Order. Ah, mas é isso mesmo. Se for Ask, eu faço um Search Order Ask ou um Search Order Desk. Ok. E o Cancellation None. Ok. Então é isso aí que a gente está buscando, né? E aqui eu faço um Search Result, né? Current Page. Tem que ser a 1. Porque eu busquei a 1, né? Eu vou até pegar do Input mesmo para não ter erro. Search, na verdade, eu chamei esse cara. Aí eu passei o New Search Input logo ali, né?

**[07:43]** Mas enfim, a gente pode colocar a 1 aqui. O tamanho também pode ser 10. O total esperado. Bom, como eu criei o item 165, eu espero que seja o 5, né? O tamanho aqui do item 165 também, né? E aqui, em vez de dar o Item to List, eu preciso dar um For, né? Fazer um For aqui. Que vai ser... E, na verdade, antes eu preciso também clonar a nossa lista, né? Cloná-la ordenada. Então eu vou fazer aqui var, né? Ordered List. Vai ser igual a nossa fixture. Fixture. Clone... Clone Categories, Ordered List, né?

**[08:30]** A gente só tem que mudar esse nome que eu acabei esquecendo de mudar ali, mas a gente já vai mudar lá. Eu passo o exemplo List, vírgula, né? Nosso Order By e o nosso Order. Só que o Order, na verdade, eu preciso pegar esse cara aqui. Vou fazer aqui. var inputOrder igual a... Vou pegar esse cara aqui. inputOrder, ok. E aqui também inputOrder. Beleza.

**[09:16]** Então aqui o integer vai me retornar uma lista ordenada. Já na ordem, né? Eu faço um For agora. E aí eu vou optar por índice, né? For. índice igual a zero. e menor do que ourOrderedList. .count e mais mais. É, aqui ele até fez pertinho. Então o que ele fez aqui, né? O searchResult, itens i, né? searchResult é o que veio, itens i, .name, shouldBe, isso. name e type, que são os dois que eu testei aqui embaixo, realmente.

**[10:04]** É, é isso mesmo. Ele acabou interpretando certinho e pegou certinho. É isso que eu preciso fazer. Aqui ele está retornando, eu acho que ele está querendo impulsivar. Então ok, eu uso o var aqui. Beleza. E o que ele está fazendo? Itens i, name, shouldBe, orderedList, name e type. Belezinha aqui. Enquanto aqui eu ordenei esse cara. Deixa eu só quebrar pra cá. Isso aqui é a ordenação. E bom, de maneira geral, penso que é isso. Penso então que o nosso order aqui também está ok. Deixa eu executar o nosso teste, pra ver se realmente vai... Aqui eu estou testando com name, name, id, id, createJet, createJet. Teste, vamos executar o nosso CardTest.

**[10:50]** Ah, na verdade, tem esse cara que eu ia mudar o nome, que eu acabei esquecendo. Carinha aqui. Na verdade é cloneListOrdered. Next. Ok, boa. Agora sim vamos rodar esse teste e ver. Run. Opa, um passou aqui.

**[11:43]** Provavelmente nas partes de ordenar o createJet. E os outros não passaram, que realmente é o que a gente precisava. Não passasse, né? Porque a gente não... A gente ainda não, de fato, implementou. Então realmente não tem ordenação ainda. Então beleza, não passou. Na próxima aula a gente parte pra implementar essa questão aí de ordenação no nosso repositório. Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementando a busca textual](../m13-infra-castmembers/f336-m13-a17-implementando-a-busca-textual.md) · [Implementando a busca ordenada](../m13-infra-castmembers/f336-m13-a19-implementando-a-busca-ordenada.md) →
