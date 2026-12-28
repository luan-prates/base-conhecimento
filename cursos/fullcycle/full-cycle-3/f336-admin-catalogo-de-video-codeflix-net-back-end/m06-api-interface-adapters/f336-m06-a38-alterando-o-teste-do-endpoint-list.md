---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 38
titulo: "Alterando o teste do endpoint list"
duracao: "06:38"
status: transcrita
conteudo_id: 8197
video_id: "4de526dd-178b-4932-a599-2a3bee07b58c"
temas: []
---

# Alterando o teste do endpoint list

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Alterando os demais endpoints com a response com data](../m06-api-interface-adapters/f336-m06-a37-alterando-os-demais-endpoints-com-a-response-com.md) · [Alterando o endpoint de listagem para responder com meta e data](../m06-api-interface-adapters/f336-m06-a39-alterando-o-endpoint-de-listagem-para-responder.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, seguimos aí para os finalmentes da nossa API da parte de categoria. Então, agora falta somente a parte da listagem, né? Porque a listagem, conforme a gente viu, a gente precisa do Mera e do Deira na listagem, né? E nos outros endpoints a gente precisava somente do Deira, né? Porque só retornava um dado. E no Delete a gente não precisava de nada. Só que a listagem a gente precisa do Mera e do Deira. Então, vamos lá primeiro, né? Para o nosso teste da listagem. Então, vamos aqui para esse cara, End to End. Bom, os testes estão todos passando, tá tudo ok. Então, agora a gente vai alterar o teste para depois a gente alterar a API, ok? Então, vamos aqui, API, Category, List Categories. E vamos lá na listagem desse cara. Aqui a gente vai fazer igual a gente fez ali no Guest. A gente primeiro vai fazer um objeto aqui temporário, para depois a gente ir lá e fazer o nosso código de implementação e depois vir aqui refatorar para usar algo do nosso código de implementação que a gente tenha definido lá, beleza?

**[00:55]** A gente vai ter aqui o class, né? Vai ser o CategoryListOutput. Nosso CategoryListOutput, o que ele vai ter? Vai ter um Mera e um Deira, conforme a gente já sabe, né? Então, a gente vai colocar aqui um próprio G mesmo. Na verdade pode ser um próprio normal aqui, né? E a gente vai falar que ele vai ter um Mera, que vai ser... Vai ser Mera mesmo? E vai ter um Deira também, né? E por enquanto a gente não tem esses carinhas aqui, mas a gente já vai ter. Ele vai ter também um Public Deira. Vai ser um Deira. Na verdade ele nem precisa do Deira, né? Porque o Deira, na verdade, vai ser uma lista. Uma lista de objetos, quer ver? Vai ser até parecido com o que ele já tem aqui.

**[01:40]** Vamos só pegar aqui. Ele retorna um ListCategoryOutput, né? Na verdade não vai ser. Se eu vier nesse ListCategoryOutput, eu vou ver que ele tem alguns carinhas aqui. Ele tem uma lista, né? eReadOnlyListCategoryOutputModule. Então é isso aqui que a gente vai precisar. E, na verdade, o nosso Deira vai ser isso. O nosso Deira vai ser isso. E o nosso Mera a gente vai criar ele aqui agora. O Mera, eu vou fazer uma nova classe aqui. Uma classe Mera. Mera. E essa classe Mera, ela vai ter o CurrentPage. CurrentPage. Vai ter um Int, né? Int.

**[02:25]** GetSet dela aqui. GetSet. Ok. Além do CurrentPage vai ter um Int aqui PerPage, né? PerPage. Também vai ter o seu GetSet. GetSet. E ela também vai ter o seu Total, né? Int. Total. Ok. E Ok. Vai ter um GetSet. GetSet. PerPage, então. Belezinha aqui. Opa! Deixa eu fazer bagunça aqui, hein? Deixa eu fechar esse cara certinho. PerPage. O Mera aqui vai ser isso aqui. Vamos aí criar um construtor, né? Só para a gente ter esses carinhas. GenerateConstructor. Beleza.

**[03:10]** Aqui também. GenerateConstructor. Esses carinhas. Ok. Então a gente vai ter aqui o readOnlyList, né? Esse carinha. E vai ter o Mera que vem nesse carinha também. Vamos pegar um teste qualquer aqui. O primeiro teste é o nosso ListCategoriesAndTotalByDefault. Perfeito. Isso mesmo. E aqui no Get não vai ser mais esse cara, né? O nosso Get já vai ser esse cara aqui. CategoryListOutput. Que vai dar bastante ruim aqui porque vai quebrar muita coisa, né? CategoryListOutput. Beleza. Já quebrou uma galera aqui pra baixo. Então a resposta não pode ser NULL, né? Output não pode ser NULL. Outra coisa também é que o Output.

**[03:55]** Output. Deira não pode ser NULL. ShouldNotBeEmpty, né? Beleza. A listagem não pode ser vazia. Isso aí também, né? Output. Mera. Output. ShouldNotBeNull também. O Mera não pode ser NULL. Na verdade, vamos trabalhar com o ShouldNotBeNull aqui no primeiro também. ShouldNotBeNull. Beleza. Colocar uma exclamação aqui só pra avisar que ele não é NULL. E aqui o Total, ele vai ficar, na verdade, no nosso... O Total vai ficar no nosso Mera, né? O Mera. O Mera que vai ter o Total. Beleza. E esse Total tá reclamando por quê? Mera.

**[04:40]** Total. IsInaccessible. É... Bom, é verdade, né? Não coloquei nada aqui. Esse carinha vai ficar tudo private. Public. E esse carinha de cima? Bom, tá belezinha. Beleza. Então agora a gente conseguiu acessar aqui. A página, na verdade, vai ser .mera também. E vai ser currentPage. CurrentPage. Ok? CurrentPage. PerPage vai ser no Mera também. Mera.perPage. Ok? O Items aqui, esse cara, ele já vai ser o data. Data. Ok? E aqui .data. E beleza.

**[05:26]** Então esse teste aqui, né? Vamos pegar aqui esse teste. É esse carinha aqui. É, na verdade mudou todos, né? Mas, ok. Vamos rodar aqui. Um deles vai quebrar, que é esse carinha aí que a gente alterou agora. Eu creio que é esse aqui. AndTotal, né? AndTotalByDefault. Esse aqui, né? Tá para ele quebrar porque ele tá esperando que venha o Mera, que venha o Data. E na verdade não vai vir nada. Beleza. Quebrou, né? Falou que o Data esperava que não fosse nu. E o que veio é nu de fato, né? Então é isso aí que a gente vai fazer lá no nosso endpoint, né? A gente vai lá e vai fazer um carinha que retorna Deira. Poxa, mas Deira a gente já tem, né? Mas também vai ter o Mera aqui embaixo. E aí a gente precisa fazer com que ele passe também no Mera.

**[06:13]** Beleza? E bom, então a gente vai lá fazer aí no nosso código de implementação, no nosso API. A gente vai fazer isso na próxima aula. Beleza? Nessa aqui a gente foca mais no teste aí para deixar o teste quebrando. E fazer a estrutura que a gente quer. Que retorna Mera e Deira. Nessa estrutura aqui. Belezinha? Então na próxima aula a gente parte para API para fazer essa adaptação. E para retornar desse jeito aí também. Beleza? Obrigadão. Espero que vocês tenham gostado. E até a próxima aula, hein? Abraço.

---

← [Alterando os demais endpoints com a response com data](../m06-api-interface-adapters/f336-m06-a37-alterando-os-demais-endpoints-com-a-response-com.md) · [Alterando o endpoint de listagem para responder com meta e data](../m06-api-interface-adapters/f336-m06-a39-alterando-o-endpoint-de-listagem-para-responder.md) →
