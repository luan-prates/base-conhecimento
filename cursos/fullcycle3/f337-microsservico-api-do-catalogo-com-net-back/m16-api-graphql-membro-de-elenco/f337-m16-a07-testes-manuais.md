---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Membro de Elenco"
aula: 7
titulo: "Testes manuais"
duracao: "04:10"
status: transcrita
conteudo_id: 12711
video_id: "e5284fe6-c66f-445c-aa0f-37cbc07b035f"
temas: []
---

# Testes manuais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Membro de Elenco](f337-m16-api-graphql-membro-de-elenco.md)

← [Implementação da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a06-implementacao-da-query-searchgenre.md) · [Introdução e criação da Test Fixture](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a01-introducao-e-criacao-da-test-fixture.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e para nós finalizarmos esse módulo nós iremos executar alguns testes manuais na nossa busca de membros de elenco através da nossa API GraphQL. Antes disso eu gostaria de mostrar algumas coisas que eu adicionei aqui no projeto. A primeira delas é uma adição bem simples é só essa essa linha aqui especificando qual é o tipo de script que nós estamos utilizando aqui, então é o script bash, adicionei no nosso start.sh e além disso eu também adicionei aqui um arquivo JSON na pasta ELK dentro da pasta sandbox com o mapeamento das propriedades do índice de castMember. Então você pode aí muito facilmente criar esse índice aí no seu ambiente sandbox utilizando esse mapeamento, beleza? Então esse arquivo já está no nosso na nossa solution, eu já vou fazer o commit desse arquivo, já vou fazer o push e você pode obter esse arquivo lá do nosso repositório, tá? Já coloquei aqui a aplicação para rodar, ela já está executando e agora nós vamos até o nosso navegador, aqui nós temos a interface gráfica do banana cake pop através do qual nós conseguimos realizar as nossas queries e mutations, tá? Se nós observarmos aqui nós já vamos ter o nosso esquema atualizado, então nós temos aqui o nosso castMembers que retorna um castMember, um search castMember payload, melhor dizendo, e nós temos aqui também os parâmetros opcionais que nós definimos para essa query, page, query, page, search, search e direction. Então nós podemos navegar aqui, visualizar todos os tipos que nós temos e assim por diante, tá? Bom, mas vamos voltar aqui para operações, nós vamos

**[01:40]** escrever aqui na nossa query, mas para que a gente tenha algum resultado, para que a gente receba alguma informação de volta, é claro que nós precisamos já ter criado o nosso índice e também já ter adicionado alguns documentos. Então aqui na nossa DevTools você pode observar que eu já havia adicionado aqui do lado esquerdo o mapeamento, né? Eu já havia criado o índice de castMembers com o seu respectivo mapeamento e além disso eu adicionei também alguns documentos, então eu tenho aqui um documento adicionado com ID aleatório, onde eu estou adicionando um ator, Robert De Niro, eu tenho aqui a adição de um outro ator também, Tom Hanks, type 2, o type 2 indica que é um ator, e eu tenho aqui por fim a adição de um diretor, Christopher Nolan, tá? Então esse type aqui indica se é um ator ou diretor. Então nós temos três documentos aqui no nosso índice, quando nós executarmos a nossa query, que será a seguinte, deixa eu copiar aqui e já definir, então nós estamos definindo aqui uma query com nome qualquer, que no caso eu coloquei castMembers, e aqui está de fato a operação conforme nós definimos, o nosso field castMembers com todos os seus fields internos, os seus campos internos, os seus inner fields, que é o currentPage, prePage, total, items e aqui todos os campos do castMember. Se nós executarmos, nós iremos receber aqui todos os castMembers, tá? Nós temos aqui o Christopher Nolan, o Robert De Niro e o Tom Hanks. E é claro que nós podemos executar buscas, ordenação e assim por diante, como por exemplo, nós podemos definir aqui um search, onde nós vamos colocar Nolan, nós estamos pesquisando por Nolan, quando nós rodamos, nós recebemos o total de um item,

**[03:21]** nós podemos ver aqui o toro é igual a 1, e nós temos o Christopher Nolan como sendo um director. Então aquele número aqui, ele já foi transformado em uma string, que corresponde ao tipo diretor, essa é a desserialização padrão realizada aqui, quando nós estamos trabalhando com o nosso Strawberry Shake, ou melhor dizendo, vamos verificar aqui qual é o nome do package, que eu acabei me esquecendo, nós estamos trabalhando com o Hot Chocolate, tá? O Strawberry Shake, a parte do client. E bom, dessa forma nós já verificamos que tudo está funcionando, você pode ir brincar um pouquinho, brincar com a parte de paginação, ordenação, mas aqui nós já vamos verificar que tudo está integrado corretamente e funcionando. Eu espero que você esteja gostando, e nós nos vemos no nosso próximo módulo.

---

← [Implementação da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a06-implementacao-da-query-searchgenre.md) · [Introdução e criação da Test Fixture](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a01-introducao-e-criacao-da-test-fixture.md) →
