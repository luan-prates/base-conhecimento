---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 35
titulo: "Testando a ordenação da busca no Video repository"
duracao: "13:05"
status: transcrita
conteudo_id: 10398
video_id: "4e33a227-e7e5-43a8-a158-ec5050abc559"
temas: []
---

# Testando a ordenação da busca no Video repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando a busca textual do VideoRepository](../m17-videos-repository/f336-m17-a34-implementando-a-busca-textual-do-videorepository.md) · [Implementando a ordenação no search do VideoRepository](../m17-videos-repository/f336-m17-a36-implementando-a-ordenacao-no-search-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula que a gente vai dar para o segmento, então, né, aqui ao nosso Video Repository, né, aos testes. E a gente vai fazer um teste diferente, né. Diferente não, na verdade, né. Igual o outro que a gente fez, mas diferente dos últimos aqui que a gente fez nesse repositório, que é o teste referente à ordenação. E aí a gente vai pegar aqui um exemplo do que a gente fez lá no nosso Genre, né. Vamos aqui, Genre Repository, teste. E aí tem aqui o nosso teste de ordenação. Search Ordered, ok? A gente vai copiar esses carinhas aqui, vai ser algo bem parecido. Aqui também, Ordered By, belezinha. E aí como que a gente fez aqui? Vamos lembrar, a gente tinha aqui a nossa fixture, né, que ela tem um clone, faz um clone ordenado, e aí a gente vai precisar fazer esse carinha também, né.

**[00:52]** E, no fim aqui, a gente acaba, né, fazendo ele gerar o ordenado aqui, né. O nosso Search Input vai de 1 a 20, aí aqui a gente passa sem a busca, Ordered By a gente recebeu aqui, e o Ordered a gente recebeu ali. Lembrando que o Ordered, na verdade, ele vira o Search Ordered, a gente recebe ali, onde a gente faz aqui toda essa tratativa, né. Então, bom, vamos lá. O nosso Vídeo Repository Test. Vou copiar esse carinha aqui, criar um novo. Search By Title, Search By Title, criar. E vamos lá. Beleza, a gente fez esse carinha aqui. Aí a gente vai ter o Search Ordered, né, Search Ordered.

**[01:40]** Aqui também, Search Ordered. Novamente, os parâmetros ali a gente pode copiar naquele último, né, vir aqui e colocar todos aqueles parâmetros. Eita, na verdade, eu acabei copiando o método novamente, né. Os parâmetros aqui, belezinha. E é o que a gente tem, só que ao invés de Name vai ser Title, né. Mas aqui também vamos colar aqui esse cara. Os parâmetros, beleza. Só trocar aqui esse Name pra Title. E aqui também Title, beleza. ID, Created Address, até aí tudo bem. Bom, Search Ordered, ok. Tá aí como esses carinhas não foram usados, vamos usar eles.

**[02:27]** Aqui a gente já não precisa mais gerar, a gente pode gerar um cara randômico mesmo. Vem aqui. E gera um cara randômico então. Get Example Video List, beleza. Vou gerar 10 caras, até aí tudo certo. Bom, vou cadastrar esses caras, né. Ali, belezinha. Clio React Database. Na verdade o nosso context não é de React. Video Repository, beleza. Video Repository React DB Context, ok. E aí o Search, a gente mantém aqui. Eu quero a página 1, pode trazer 20, então sempre vai trazer todos. A gente quer testar só a ordem ali que se ordenou corretamente. Esse carinha aqui não precisa de nada.

**[03:12]** E aí a gente tem aqui o nosso Order By. Então a gente traz o Order By pra cá. E a gente tem também o nosso Order, né. E aí a gente faz aquela questão de vir aqui. Var Order Enum Igual. E aí aqui ele dá um Enum Parts, mas aqui a gente tem um tipo que é o Search Order, né. Então aqui, SearchOrder.ask. Então se o nosso Order. Se o nosso Order for igual a ask. Aí ele tem que dar um toLower, né. Se for igual a ask, a gente traz o SearchOrder.ask. Caso contrário, a gente traz o SearchOrder.

**[04:00]** Caso contrário, a gente traz o SearchOrder.desk. SearchOrder.desk, belezinha. Ok, e aí a gente vai lá, dá um New Search. E aí aqui a gente passa o nosso Order Enum. Ou SearchOrder também, né. SearchOrder ficaria mais bonitinho. Vamos passar aqui pra SearchOrder. SearchOrder, ok. Beleza, SearchOrder aqui. E show. E aí eu vou lá seguir. Aí a gente vai lá, vai no Impostor, dá um Search. E aí, na hora que a gente deu esse Search, a gente espera que do outro lado, no Result, venha ordenado ali, bonitinho, né. Mas pra gente testar se tá ordenado ou não, a gente vai ter que criar uma lista aqui. var argred list.

**[04:48]** E aí a gente vai usar a nossa fixture. A gente vai fazer igual a gente fez ali no nosso outro teste, né. fixture clone list argred. E aí a gente passa o quê? A gente passa o nosso input e o nosso example list. Vamos lá. Example list e o nosso input. Pra esse cara. E até aqui, vamos deixar esses carinhas aqui que a gente já vai chegar neles. E aí bora lá, novamente, no nosso Gmail Repository. Só pra gente pegar aqui como que a gente fez, né. Pega esse cara. Ah, na verdade ele era... A gente poderia passar esses dois, né. Ou passar o id também, né. A gente acabou passando o id, tá tranquilo. Cadê o input, né, o id não. Vou passar o input também.

**[05:33]** Aqui tá tranquilo, também vai conseguir. Vamos fazer diferença nisso, né. E aí aqui a gente faz toda essa questão aqui, né. A gente vai pôr esse cara. Vamos voltar lá. E aí aqui a gente vai gerar esse cara. Tchan, tchan, tchan. Generate method, beleza. Vamos escorrer lá nele. Beleza, gerou. Interno, pode ser public mesmo. Não precisa ser interno aqui não. Public. Opa. Public. Belezinha. Aí veio o método. Aí veio o nosso... Ah, não precisava ser object, né. Engraçado ele ter que trazer do object aqui. Vamos voltar lá e ver como que esse cara tá. Esse input aqui nem tem, né. Na verdade é search input.

**[06:21]** Tá explicado. Beleza. E aqui, opa. Vamos ver como que tá lá no outro. Var list clone igual a new list, né. E aí é vídeo. Vídeo. E aí recebe, né. A nossa lista ali que é o examples video list. Examples video list. Beleza. Ardor and memorable. E aí vai de novo. Ardor and memorable. E aí vai depender do nosso... Ardor by to lower, né. Que na verdade aqui a gente pode passar pra ser input.

**[07:07]** Ardor by. To lower. E nosso outro carinha vai ser input ardor. Input. Ardor. A gente manda o switch. Aí ok. Name aqui é title, na verdade. Aqui também title. E aí se vier title ele vai ordenar pelo title. Certo. E aqui também. Se vier title ele vai ordenar pelo title. É o id. Printed edge. Ok. E por default a gente ordena pelo title. E beleza. Ele retorna essa lista. Com essa ordenação.

**[07:53]** Belezinha. Ok. Ele atua em cima de um clone, né. Só pra gente não alterar a lista normal. Ardor and memorable. Ardor and to list. A pior de todas que daria pra gente usar a lista. E depois mais boa. Fica tranquilo. Vai retornar o que a gente precisa. E aí no gem aqui, após retornar o que a gente precisa, a gente faz um for com índice pra gente conseguir bater a igualdade certinho. Que é exatamente o que a gente vai fazer ali também. A gente vai fazer um for com índice certinho pra ver se está batendo certinho a igualdade lá. Na verdade a ordem. A ordem desses caras. Então beleza. Fui lá, clonei, girei esse cara a lista clonada.

**[08:41]** E agora é a hora da gente fazer o teste. Então pra cada 20 índices ali. Índice menor que o Ardor and list. Índice mais ou mais. Beleza. Na verdade aqui ficou meio ruim nesse índice. Beleza. A gente precisa dar um count aqui. Ardor and list. Esse carinha está retornando mesmo? Eu não sei se... Acabou. Na verdade ele acabou retornando. Óbvio isso aqui. Mas na verdade é um list vídeo. List.

**[09:27]** Vídeo. Belezinha. Vamos voltar lá. Esse cara. Beleza. Ardor. A gente dá um count nele. Ok. E aí pra cada um no índice aqui. Vai até ser parecido com isso aqui. Vamos tirar esse cara. Nesse comentário. Agora ela está dentro do nosso... Beleza. Result. Opa. Isso aqui já não... Result. CurrentPage. PerPage. Isso aqui estava dentro do... Na verdade foi eu que coloquei aqui. Esses caras inventaram. Eu trouxe só o loop. Beleza. Então até aqui.

**[10:15]** Esses carinhas tem que estar fora. Beleza. Até aqui tem que bater. E aí uma vez que passou. Bateu tudo ali. A gente chega nesse cara e vai fazer verificar a item aí. Aqui o total. O total tem que bater com o nosso exemplo list. Porque eu estou trazendo tudo. .count. E o item aqui é a mesma coisa. Como eu estou trazendo tudo. exemploList.count E aí. Beleza. Show. Index zero. Index menor.

**[11:01]** ResultItem. E aí esse cara aqui a gente pode substituir. Porque na verdade o ResultItem. Ele vai ser o item do resultado naquele index. ResultItem. A gente pode arrancar daqui. ResultItem. Vai ser igual. Vou dar um var aqui. ResultItem vai ser igual ao nosso Result. .items naquele index. Ok. Enquanto que o nosso exemplo vídeo tem que ser igual a nossa lista ordenada.

**[11:51]** Naquele index. Index. Ok. E aí a gente traz essa galera toda aqui. E aí o exampleVideos. Bom, aqui já não vai ser nu. Pode ser dada a exception de index, mas nu não vai ser. Então, ok. O id tem que bater com o id. O title tem que bater com o title. Description tem que bater com o description. É o suficiente pra gente ver que veio ordenado bonitinho. Vamos rodar esse cara e ver. Claro que é pra não dar certo. Porque a ordenação ali não está rolando. Nenhuma ordenação. Mas vamos lá. Vamos ver como ele se comporta. Acho que até algum aqui vai acabar dando certo. Talvez.

**[12:37]** Ou talvez não. Porque nenhum default não está sendo executado. Então vamos ver. Beleza. Esse aqui deu certo. Algum ia dar certo. Foi por data de criação. Como foram criadas na sequência realmente. Esse cara bateu. Mas, enfim. Os outros aqui, acabou não dando certo. E na próxima aula a gente parte, então, pra implementar de fato essa questão da ordenação lá no nosso repositório também. Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Valeu, hein!

---

← [Implementando a busca textual do VideoRepository](../m17-videos-repository/f336-m17-a34-implementando-a-busca-textual-do-videorepository.md) · [Implementando a ordenação no search do VideoRepository](../m17-videos-repository/f336-m17-a36-implementando-a-ordenacao-no-search-do.md) →
