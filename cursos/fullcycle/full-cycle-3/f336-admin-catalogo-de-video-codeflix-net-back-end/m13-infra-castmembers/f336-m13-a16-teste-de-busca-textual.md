---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 16
titulo: "Teste de busca textual"
duracao: "06:31"
status: transcrita
conteudo_id: 8963
video_id: "07f33980-9ff8-4b85-921b-195b122d2006"
temas: []
---

# Teste de busca textual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando a paginação](../m13-infra-castmembers/f336-m13-a15-implementando-a-paginacao.md) · [Implementando a busca textual](../m13-infra-castmembers/f336-m13-a17-implementando-a-busca-textual.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula a gente vai dar prosseguimento aí, né, e vai começar a implementar a nossa busca textual, né, o search por um texto ali, ok? Então, bom, eu vou aqui no nosso Cache Member Repository, e aqui nele eu vou criar um novo carinha, eu vou até subir esse carinha aqui mesmo. Vou usar esse carinha como base, criar aqui um novo carinha, né. Display Name, Search with Pagination, esse cara vai ser Search by Text, ok? Aqui também, Search by Text. Vou apagar essa galerinha aqui, e bom, eu poderia criar aí novos nomes, né, enfim, fazer algumas questões diferentes aí, mas eu vou puxar aqui uma boa base do nosso teste do gênero, por exemplo, né.

**[00:54]** Aqui eu vou vir no gênero Repository Test, pegar aqui o nosso gênero Search by Text, Cadê o Search by Text? Search by Text aqui, e aí a gente criou aqui, né, alguns dados, eu vou utilizar esses mesmos dados aqui, né, claro, não são nomes de atores, não são nomes de diretores, mas já serve pra gente testar a busca textual. Se você quiser, né, fazer aí algo mais focado, né, na busca, nos nomes de diretores, etc., né, mas só pra gente não ficar muito tempo aqui nesse carinha, né, já que a gente já passou diversas vezes por testes parecidos, eu vou trazer exatamente o lógico que estava ali, ok? Então, esses aqui são os nomes, aqui eu preciso dos nossos parâmetros, né, então, todos os parâmetros aí pra bater, né.

**[01:44]** E aí a gente tem o Search, o Page, o Per Page, o Page, o Per Page aqui já deu certinho. Esse carinha aqui, não sei se vocês lembram, a gente gerava, eu vou até pegar aqui o original repositório, a gente gerava assim, né, a gente criava um Picture, Get Example List by Names, né, e aí a gente gerava uma lista com aqueles nomes, a gente vai fazer algo exatamente igual aqui, né. Vou pegar esse carinha aqui, vou fazer o Bar, né, Names to Generate, opa, Generate, vai ser igual, né, a New List, acho que vou ter que importar aqui o List, ok, e belezinha, vai ser a lista dos nomes que a gente vai gerar aí, ok.

**[02:35]** O Search aqui, na hora que eu criei o Input aqui, tem o Search, então eu vou passar ele, Search, a Order By, o Search Order, por enquanto a gente não mexe, e ok. E aí eu preciso, né, de um Get Example Cash Member List, que talvez pode até receber os Names aqui, né, mas eu acho melhor a gente criar um cara diferente, então vamos lá, vamos ver aqui. Ah, eu vou copiar esse carinha, o próximo carinha, e eu vou chamar esse cara de Get Example Cash Member List By Names, e o que eu vou receber vai ser uma lista, né, de Strings, que eu vou chamar de Names, ok. E aí o que eu farei?

**[03:22]** Farei justamente um Enumerable aqui, é, não precisa na verdade de Enumerable, vou ter o Names aqui, Names, aí eu vou dar um Select nesse Names, aqui eu vou somente criar um Body nesse cara, né, Get Example Cash Member, mas na verdade eu vou fazer aqui Var, Example igual a Get Example Cash Member, ok, eu vou dar um Example.Name aqui, na verdade eu copioi, vou adicionar um pouquinho além, na verdade eu vou Update, né, Update, e então, na verdade aqui eu posso fazer Names, né, Names, e esse Update, não é Update Names, é Update, vou passar o Names, e depois eu preciso passar também o tipo, eu vou acabar passando exatamente o tipo que ele já tem aqui, né, vou dar um Example.Type, Example.Type, ok, ah, ele apagou aqui, Example.Type, ok, e eu vou retornar esse cara, Return Example, beleza, que ele deu ruim aqui, eu acho que ele duplicou a linha, beleza, vou tirar um exemplo, né, vou atualizar o nome desse exemplo, com o nome ali do item que veio, né, pra gerar, e eu dou um List e retorno esse cara, então, Get Example Cash Member, List, By Names, então, ok, uma vez que eu tenho esse método, eu vou usar ele aqui, e vou passar, né, o NamesToGenerate aqui, NamesToGenerate, ok, então ele vai gerar com esses donos, ok, uma vez que ele gerou,

**[05:04]** aí o restante eu já tenho aqui, né, Page Per Page, Expected Quantity Items Returned, né, quantos itens eu espero que retornem, né, então, Expected Quantity Items Returned, e Expected Quantity Total, né, eu também tenho aqui um número total, porque agora o total não vai ser o total de itens que eu tenho, é o total de itens que eu tenho que se enquadrou naquele filtro, então, aqui no total, tem que bater com esse cara aqui, aqui o Items, Should Have Count, ok, e esse aqui é a quantidade total, ok, aqui é isso, né, eu vou apenas rodar o teste aqui pra gente ver que não está passando, né, o carinha que a gente escolheu foi esse cara aqui, vou dar o Run, ah, deu o debug, mas dá na mesma, só vai demorar um pouquinho mais aqui pra rodar, mas também nada demais, e aí a gente verifica, né, não está passando, e aí na próxima aula a gente parte pra implementar esse cara de fato, vamos lá, ele vai abrir todo o aparato de debugging aqui, não precisava, mas já que está rodando, também não tem problema, e ok, quebrou, né, pois, eu esperava que o total fosse um, mas encontrou nove, sempre vai trazer nove aqui, porque foram nove nomes que eu passei, então, bom, na próxima aula a gente parte aí pra implementar de fato, né, essa busca textual e fazer os nossos testes passarem, beleza?

**[06:26]** Muito obrigado por estar comigo na aula e até a próxima, abração, valeu!

---

← [Implementando a paginação](../m13-infra-castmembers/f336-m13-a15-implementando-a-paginacao.md) · [Implementando a busca textual](../m13-infra-castmembers/f336-m13-a17-implementando-a-busca-textual.md) →
