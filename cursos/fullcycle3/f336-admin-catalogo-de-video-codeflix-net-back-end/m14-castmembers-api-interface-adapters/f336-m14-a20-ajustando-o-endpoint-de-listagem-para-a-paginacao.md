---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 20
titulo: "Ajustando o endpoint de listagem para a paginação"
duracao: "05:10"
status: transcrita
conteudo_id: 9174
video_id: "b30060ac-b07d-4d49-9092-6863b6fabe34"
temas: []
---

# Ajustando o endpoint de listagem para a paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Teste da paginação do endpoint list](../m14-castmembers-api-interface-adapters/f336-m14-a19-teste-da-paginacao-do-endpoint-list.md) · [Teste da busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a21-teste-da-busca-textual-no-endpoint-de-listagem.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Bom, nessa aula que a gente vai implementar ali, na verdade é alterar apenas um pouquinho ali o nosso Endpoint pra ele realmente paginar, ok? Então, vamos lá no nosso Endpoint Opa, categoriesControllers não, na verdade é o nosso CacheMembersControllers Ok, esse carinha aqui, né? E agora a gente tá mandando de fato a paginação aí também, né? Então, esse cara vai precisar receber também a paginação Vou quebrar aqui só pra ficar um pouco mais fácil, então E aí eu vou criar uma aqui, fromCarrie, né? Vamos lá, fromCarrie, ok? Que vai ser o page, né? Vai ser um inteiro Page, ok? E aí a gente vai ter também um fromCarrie, onde eu vou passar um name pra ele, né? Porque a gente, lembrando que a gente tem aqui que receber um contato que já estava previamente feito Aonde é Snipcase, né?

**[00:49]** Então, eu vou passar um name aqui Name, onde o name vai ser perPage, só que per, underline, page Ok? Também vai ter um int perPage Belezinha O que a gente fará? Na verdade aqui eu acabei vacilando, né? Esse cara é foda E aí eu coloco a vírgula, beleza Na verdade, o que a gente fará? Input.page Opa! Input.page Igual Na verdade, esse cara, ele acaba que eu posso não passar também, né? Igual eu já não passei ali antes Esse cara aqui também eu posso não passar Ele pode acabar vindo nulo, né? Então, o que eu vou fazer, na verdade, vai ser o seguinte If Page IsNotNull Opa! IsNotNull Aí eu faço o nosso input.page Input.page Igual a page Outra coisa aqui If PerPage IsNotNull O que eu faço aqui?

**[02:05]** Input.perPage Igual a perPage PerPage Beleza Ele está dando um erro aqui Ah, claro, né? Está falando que, poxa Mas aí aqui a gente põe .value .value Para garantir que ele É o que a gente já verificou, né? Se não é nulo, então eu posso pôr .value .value vai ser realmente o inteiro ali Beleza Bom, perfeito, então vamos rodar novamente esse teste aqui Para ver se agora ele passa Vamos lá Vou pegar aqui esse teste da paginação, rodar E vamos ver Vai lá, e agora em tese É para estar tudo belezinha, né? Espera aí, só confirmar, mas em tese é para estar tudo ok Passou Opa, teve um ali que não passou Vish, na verdade só um que passou Ah, esse daqui Current page to be 1 But found 2 Page 2 Ah, tá É, o erro na verdade Foi um erro no meu teste Acabei vacilando aqui no teste, né?

**[03:28]** Porque o page aqui Tem que ser igual ao page que eu Mandei, né? Na verdade aqui eu estou vendo O teste de 2015, né? Deixa eu ver o teste Vish CacheMembers API test Esse cara aqui Na verdade o current page aqui Na verdade tem que ser o page que eu acabei de mandar Que eu mandei E o per page É, o per page nem está aqui Mas agora a gente vai adicionar também Que a gente precisa testar ele Per page Vai ser o per page que a gente passou também Vamos lá Per page Bom, beleza? Vamos então ver se o teste passa agora Roda a escala Vamos lá Passou, passou Passou e passou Agora vamos rodar a galera toda aqui do Vish CacheMembers Só pra gente garantir que Não... Ah, na verdade Esse é o primeiro teste que a gente fez Realmente mais complexo Mas vamos testar também esses outros dois que a gente tinha feito antes O Return Empty e o Vish Também continua tudo belezinho com eles Garantir que não quebrou nada Beleza, então, perfeito Na próxima aula a gente parte ali também Pra testar então a busca textual Beleza? Bom, obrigado Por estar comigo mais uma aula e até a próxima, valeu, abração

---

← [Teste da paginação do endpoint list](../m14-castmembers-api-interface-adapters/f336-m14-a19-teste-da-paginacao-do-endpoint-list.md) · [Teste da busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a21-teste-da-busca-textual-no-endpoint-de-listagem.md) →
