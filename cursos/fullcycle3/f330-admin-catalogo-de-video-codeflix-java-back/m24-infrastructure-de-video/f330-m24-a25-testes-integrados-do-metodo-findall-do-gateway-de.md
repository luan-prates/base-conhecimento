---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 25
titulo: "Testes integrados do método findall do gateway de video pt 2"
duracao: "12:03"
status: transcrita
conteudo_id: 9993
video_id: "fc13ca0c-59ff-45d0-9444-05640b067e85"
temas: []
---

# Testes integrados do método findall do gateway de video pt 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Testes integrados do método findall do gateway de video pt 1](../m24-infrastructure-de-video/f330-m24-a24-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Corrigindo problemas de refactors](../m24-infrastructure-de-video/f330-m24-a26-corrigindo-problemas-de-refactors.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai continuar a implementação dos testes integrados do nosso querido FindAll, que da última aula a gente deu uma pausa porque a gente tinha feito bastante, são bastante testes aqui. E agora a gente precisa fazer os testes parametrizados e o teste entender o problema que estava acontecendo com a busca por termo. Então, bora lá. A gente parou, se eu não me engano, aqui no all. Esse cara ele está quebrando porque o termo que a gente está utilizando ele não está funcionando direito. A gente está passando um termo e ele não está retornando e quando não usa o termo ele retorna corretamente.

**[00:46]** Então é o seguinte, para a gente fazer o teste do termo logo, ao invés de a gente fazer um teste a parte só pra ele, a gente já tem aqui, que é o given a valid term, que é o teste filtrando por termos. Então vamos usar esse cara aqui para corrigir já o nosso problema. Antes disso eu vou vir aqui no general mysql gate, só para trazer a estrutura do teste de termo que tem aqui, para ficar um pouquinho mais fácil da gente usar. Beleza. Então eu vou colocar aqui given a valid term, é isso aqui que a gente precisa. mockvideos. E esse meu mouse bugado aqui? Está bugado aqui pra mim. Mas enfim, mockvideos. A gente vai fazer aqui por type, uma ordenação. Vai ser meio diferente isso, mas ok.

**[01:39]** Vamos trazer estes dois aqui pra baixo, que são eles que a gente quer testar. E aqui vai ser title. E aqui é expected video. Beleza. Então, quando a gente buscar aqui por system, deveria retornar esse cara. Então por system, deveria retornar esse cara. Quando a gente buscar por cometa, ou microservice. Vamos usar aquele termo que é melhor. Microservice, de microserviços.

**[02:31]** Empreendedorismo, vamos colocar aqui. Empreendedorismo, deveria retornar este aqui. E já, já, bom, como a gente criou quatro, vamos fazer um teste buscando por quatro. Vamos colocar 21 e deveria retornar esse cara aqui. Então 21, deveria retornar esse cara aqui. Beleza, então aqui uma busca por termo deveria funcionar e retornar esse cara, deveria retornar pelo menos um elemento pra cada um deles. Vamos dar uma olhada pra ver se retorna, ou porque que não retorna. Ok, não retornou, expect zero. Vamos dar uma olhada na query pra ver como é que tá.

**[03:17]** Então, select video ID, description, created yet, updated yet, from videos, inner join cast member, inner join categories, inner join genres, where, alguma coisa tá nulo, ou seja, nulo é nulo? Não é, porque a gente filtrou por um termo. Então, onde systems nulo, falso, are, upper title, like, system. Eu acho que o problema tá aqui, galera. Aqui a gente tá dando um upper, e a gente colocou um upper lá, like não colocamos, o like não tá com o upper. Então vamos criar um outro metodozinho, um helper, que é o upper aqui, que ele simplesmente chama o toUpperCase, e se não for nulo, é claro.

**[04:18]** Então aqui a gente chama o upper antes. Show de bola, chamou o upper antes. Vamos agora rodar o teste de novo pra ver se ele vai passar. Em tese, deveria passar. E, opa, quase passou, expected, system, mockvideos, ah tá, é porque eu esqueci de tirar o, esqueci de tirar aqui os parâmetros, né, por isso que assim não vai, né, guys, assim não vai. Bora de novo. Papapam, legal, passou, retornou 2, esse aqui retornou 0, qual que foi esse aqui?

**[05:18]** Não cometa esses erros ao trabalhar com o micro. Microserve, e esse aqui retornou 2, sendo que a gente só tem 1. Tá, vamos colocar o nosso distinct aqui, né, pra ele fazer um distinct dos dados e não retornar dados duplicados. Ok, agora vamos rodar de novo pra ver o porquê que esse cara aqui, ah tá, não, verdade, vamos ver se é algum type ali.

**[06:03]** Beleza, passou, só esse aqui que não passou. Não cometa esses erros ao trabalhar com o microserviços, tá sendo criado lá embaixo. Vamos ver, vamos ver se a gente filtra por cometa. Ah, não, entendi o que tá acontecendo, ó, esse cara ele não tá sendo retornado, não tá sendo retornado de qualquer forma, por mais qualquer coisa que a gente filtre, então vamos voltar pro filtro aqui atual.

**[06:55]** Sabe por que que ele não tá sendo retornado? Porque ele não tem relacionamento com ninguém, ó. Tá vendo, ele não tem nenhum relacionamento com ninguém, e na nossa query a gente tá usando join, na verdade a gente tem que usar left join, passou despercebido, porque mesmo que não tenha relacionamento com esses caras, eu quero trazer o vídeo se ele der match. Se ele der match aqui, então vamos lá no teste de novo, vamos novamente executá-lo. Voltei a string original que a gente tava usando, microservice, ela dá match com aquilo que tá escrito, então deveria retornar a questão com clue perfeito, que era o left join. Excelente, então os dois problemas resolvidos, o problema da busca pro termo, que tava sem o upper, esse aqui que é quando a gente tenta fazer uma busca pra um vídeo que não tem relacionamento, que faltou o left, e o distinct que tava retornando, acho que pode ser algum bug do hfql mesmo, o h2, o banco de memória que a gente tá usando, que sem o distinct tava retornando duplicado, então agora a gente já sanou esse problema também.

**[08:07]** Genial, agora vamos pro próximo, a gente tem que trazer do sort and direction, é esse aqui, vamos trazer esse cara, mockvideos, aqui vai ser por title, aqui por title também, aqui a gente vai mudar pra tudo que é 5 para 4, que é o que a gente tem no banco, e aí quando for title ask, é este, não, é este cara aqui, porque tem um 2 na frente, title desk é este carinha aqui, created at ask é este carinha aqui, e created desk é este aqui, é o aulas, ele foi o último a ser criado lá.

**[09:00]** Perfeito, e aí a gente tem que mudar a query aqui, porque tá usando a query do, opa, tem que ir até aqui, beleza, e aqui é title, e aqui é vídeo, show de bola, esse aqui tá feito, agora tem que fazer esse aqui do paging, cadê, então vamos trazer o paging aqui pra nós, esse aqui é vídeos, mockvideo, por padrão vai ser title, ok, a gente tem que substituir esse cara por estes aqui, e aqui é title também, e aqui é, opa, title, trazer pra cá, e title aqui também, perfeito, já tamo aqui fazendo, agora é só ajustar esse cara aqui, então, como a gente tá buscando por 2, a gente só vai ter 2 páginas, né, então na página 0, ao filtrar por per page 2, deveriam retornar 2 de 4, e como é title ask, então deveria retornar esse, cadê, actual, acertei, actual title, deveria retornar esse,

**[10:44]** e deveria retornar o aulas, que são os 2 primeiros, aqui, deveria retornar o aulas, depois vem o não cometa os erros, e por último o system design, e por último o system design, perfeito, vamos rodar todos os nossos testes aqui, pra ver se todos estão passando bonitos e bem feitos, excelente, então finalmente fizemos todos os nossos testes aqui, então o find all começa aqui, given empty params, should call find all, empty videos, should call find all retorna vazio, dado uma categoria, dado um cast member, dado um gênero, com todos os parâmetros refinando bem a busca, faz o teste de paginação, faz o teste de busca por termo, faz o teste de ordenação, excelente, é isso que eu chamo de métodos bem testados, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do método findall do gateway de video pt 1](../m24-infrastructure-de-video/f330-m24-a24-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Corrigindo problemas de refactors](../m24-infrastructure-de-video/f330-m24-a26-corrigindo-problemas-de-refactors.md) →
