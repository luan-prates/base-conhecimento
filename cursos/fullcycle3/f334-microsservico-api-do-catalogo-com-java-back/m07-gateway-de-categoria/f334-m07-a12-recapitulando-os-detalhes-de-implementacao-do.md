---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 12
titulo: "Recapitulando os detalhes de implementação do gateway"
duracao: "08:44"
status: transcrita
conteudo_id: 11179
video_id: "647151ac-4997-44dd-9a41-7cf0d5bdec7c"
temas: []
---

# Recapitulando os detalhes de implementação do gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Implementando o método findAll do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a11-implementando-o-metodo-findall-do-gateway-de.md) · [Boas-vindas ao módulo de change data capture com kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a01-boas-vindas-ao-modulo-de-change-data-capture-com.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula, e na aula de hoje a gente vai recapitular aqui a implementação e também fazer um teste de regressão, subindo nossa aplicação, brincando com o GraphQL e vendo que ele está sendo persistido no nosso documento search. Então, primeiro de tudo, o que a gente vai fazer? A gente vai tentar subir a nossa aplicação. Deixa eu ver o meu dockerzinho, meu docker está parado, eu vou resumir a minha stack, ou seja, eu vou inicializar aqui o meu Elasticsearch. Enquanto ele sobe, eu vou vir aqui no meu main, deixa eu ver aqui o development, ele está excluindo o Elasticsearch, então eu vou rodar com o perfil de sandbox.

**[00:53]** O único problema é que o meu sandbox não está desconfigurando o meu queridinho parte de segurança, então eu só vou deixar de configurar a parte de segurança aqui, que é o cloak, etc. Vamos rodar aqui com o sandbox, então vou rodar com o modo debug mesmo, porque daí a gente consegue colocar os breakpoints. O que ele está reclamando? JWT decoder. Tá bom, é porque ele não está no nosso security config, ele só está para development e not sandbox.

**[01:58]** Então, vamos executar de novo. Beleza, agora nossa aplicação subiu. Vamos brincar então lá no nosso GraphQL. Vamos aqui, localhost graphql404, deixa eu ver o que pegou aqui, API. Deixa eu ver se só no development a gente colocou isso aqui, no sandbox isso aqui também é útil. Então vamos colocar aqui, vamos rodar de novo a aplicação. Show de bola, agora se a gente for lá no nosso querido, ele vai estar retornando.

**[02:50]** A gente até já tinha umas brincadeirinhas aqui. List, vamos comentar isso aqui. Ou melhor, vamos executar aqui o list e a gente vai lá no nosso category gateway. A gente até pode colocar um breakpoint aqui, vamos ver o que acontece. Não é, beleza, vamos ver o que acontece, caiu no nosso breakpoint. Paginação, bonito, página 0, vamos deixar rolar, vamos ver o que acontece. First query, aulas, lives, aulas e lives. Aparentemente a gente tem coisa no nosso elasticsearch.

**[03:37]** Categoria, aulas e lives, realmente a gente tem coisa no nosso elasticsearch e coisa antiga ainda. A id 1 e a id 2, acho que foi dos últimos testes que a gente fez. Bom, vamos tirar isso aqui, na verdade a gente vai deixar simplificado mesmo. Categories, beleza, agora o que a gente pode fazer então? Vamos fazer o save, uma mutation, vamos criar um cara novo. Save input, mentoria online, vamos enviar, mentoria online, beleza. Se a gente então comentar esse aqui e descomentar esse aqui, a gente vai ter o nosso terceiro cara aqui.

**[04:32]** Se a gente vier aqui de novo, a gente tem o nosso terceiro cara aqui já persistido no banco. Bacana, então, será que a gente já consegue também usar o terms aqui? Espera aí, vamos fazer esse teste. Vamos ver como é que está o nosso esquema. Tem os parâmetros aqui, vamos testar a nossa paginação. List categories, a gente pode receber parâmetros aqui. Esses parâmetros aqui, então. Search. Page, per page, sort, direction.

**[05:28]** E a gente vai passar justamente aqui. Search, dois pontos search, page, dois pontos page, per page, dois pontos per page. Vamos quebrar uma linha aqui, vamos fazer tudo aqui na salsichão mesmo. Sort, sort, direction, direction, beleza. Então já tem suporte a todos os parâmetros ali. Isso aqui, a gente vai apagar. E aí o que ele espera basicamente é do search.

**[06:14]** Vamos colocar aqui, ao. E aí vamos executar, filtrou só aulas. Vamos colocar aqui também o page, que é a página zero. A gente pode colocar aqui per page, um. A gente pode colocar aqui o sort, name, e direction, ask. Então se a gente executar, ele vai continuar retornando. Se a gente colocar página um, retornou vazio. Vamos voltar, vamos não usar filtro, ele retornou só um elemento.

**[07:00]** Se a gente usar desk, mentor de online, dois. Mentor de online, lives, ask, legal. Vamos então aqui, agora mudar para created at. Ok, vamos colocar tudo. O created at desk. Beleza. Direction, sort. Vamos retornar aqui. A gente não mapeou o created at. Mas ok.

**[07:47]** O desk, só isso que eu fiquei confuso aqui. Doze, dezoito. Ah, eu mandei na hora de criar uma data aleatória, por isso ok. Se a gente utilizar o sort id, desk, e ask. Beleza, está funcionando. Bom, na verdade eu acho que é isso. Acho que a gente já conseguiu testar bem aqui os nossos arquivos. A nossa integração com o GraphQL e com o Elasticsearch. Está tudo funcionando perfeitamente. Espero que vocês tenham gostado aí dessa integração com o Elasticsearch.

**[08:33]** Dos testes, da forma como foi feita. Fiquem à vontade para mandar feedback, para mandar dúvidas. E vejo vocês na próxima aula.

---

← [Implementando o método findAll do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a11-implementando-o-metodo-findall-do-gateway-de.md) · [Boas-vindas ao módulo de change data capture com kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a01-boas-vindas-ao-modulo-de-change-data-capture-com.md) →
