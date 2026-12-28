---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Membro de Elenco"
aula: 4
titulo: "Criação do arquivo SearchCastMember.graphql para testes"
duracao: "04:11"
status: transcrita
conteudo_id: 12708
video_id: "6d5c8491-dab0-49d6-b0bf-6299bb2193dc"
temas: []
---

# Criação do arquivo SearchCastMember.graphql para testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Membro de Elenco](f337-m16-api-graphql-membro-de-elenco.md)

← [Criação das Test Fixtures](../m16-api-graphql-membro-de-elenco/f337-m16-a03-criacao-das-test-fixtures.md) · [Testes e2e da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a05-testes-e2e-da-query-searchgenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos criar o arquivo GraphQL para representar essa busca de membros de elenco, para representar o SearchCastMember. Então, na pasta SearchCastMember que nós criamos lá no anterior, nós iremos criar um arquivo do tipo GraphQL. Eu tenho um plugin aqui do GraphQL instalado no Rider, e é por isso que eu tenho o template de GraphQL. Recomendo que você instale, caso você esteja utilizando o Rider, ou caso você esteja utilizando o Visual Studio, imagine que tenha também algum plugin relacionado a GraphQL que possa ajudar aí no momento de escrever as suas queries e assim por diante. Então, nós teremos aqui agora um SearchCastMember.GraphQL. Beleza? Aqui dentro nós vamos definir uma query. Então, nós escrevemos aqui query, e depois nós escrevemos o nome da nossa query, que no nosso caso vai ser SearchCastMember, porém poderia ser qualquer outro nome. Inclusive, aqui quando nós testamos categoria, eu acho que foi DeleteCategory, nós criamos uma mutation chamada DeleteCategoryOperation.

**[01:03]** Então, pode ser qualquer coisa. Lembrando que este nome é o nome que vai ser identificado lá no nosso cliente. Então, daqui a pouco nós vamos visualizar isso. Aqui dentro nós passamos todos os parâmetros que nós esperamos receber na nossa query, que no nosso caso são os parâmetros de paginação, ordenação e busca. Então, eu vou copiar aqui. Eu já tenho eles mais fácil aqui. Nós temos o Page, o PerPage, o Search, o Search e o Direction. Beleza? O Direction é do tipo SearchOrder, que nós temos definido no nosso esquema. E aqui dentro nós teremos agora as nossas operações. Nós poderíamos ter várias queries aqui dentro, porém nós teremos uma única query, que é a QueryCastMembers. Inclusive, nós temos aqui o IntelliSense nos ajudando. Então, o IntelliSense, ele identifica os arquivos de esquema na nossa Solution e nos entrega as operações que são definidas. As operações e os tipos e assim por diante. Então, CastMembers, nós vamos passar aqui os parâmetros que nós estamos recebendo. Então, nós vamos passar cada um deles aqui. Page é igual a Page, PerPage é igual a PerPage e assim por diante. E agora, basta nós definirmos os campos que nós queremos receber. E para o nosso caso, nós gostaríamos de receber todos os campos. Nós vamos receber aqui o CurrentPage, nós vamos receber o PerPage, o Total e nós vamos receber o Items. Porém o Items, ele é um tipo complexo, então nós precisamos definir os campos dentro desse Items. E nós iremos receber todos os campos disponíveis. Name, se nós apertarmos aqui Ctrl mais, Ctrl espaço, quer dizer, nós temos aqui a lista de campos.

**[02:43]** Então, Type e CreatedAt. Beleza? E esse aqui é o arquivo que representa a nossa operação GraphQL que nós iremos testar. Então, nós vamos dar um build aqui nesse projeto. Beleza? Vamos verificar aqui. Bom, nós temos aqui que os clients foram gerados, o nosso catálogo client foi gerado, mas tem um detalhe que talvez eu tenha esquecido. Nós precisamos garantir aqui que o nosso SearchCastMember seja copiado para a pasta de Output. Então, eu vou dar um OK. Eu vou dar aqui um build novamente. Beleza? Agora o nosso client vai ser regerado. Perfeito. Para nós verificarmos se deu tudo certo, nós podemos navegar até a nossa Feature, até a nossa TestFeature, onde nós temos acesso aqui ao nosso GraphQL Client, e nós podemos verificar se nós temos o SearchCastMember. E aqui está, nós já temos o SearchCastMember, que é um método que quando nós... Na verdade, é uma propriedade que possui o método ExecuteAsync, e esse método, ele espera os parâmetros que nós definimos e ele retorna um OperationResult de ISearchCastMemberResult. Então, nós já temos tudo pronto, de fato, para o nosso teste, e esses testes nós iremos criar na nossa próxima aula. Espero que você esteja gostando. Vejo você lá!

---

← [Criação das Test Fixtures](../m16-api-graphql-membro-de-elenco/f337-m16-a03-criacao-das-test-fixtures.md) · [Testes e2e da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a05-testes-e2e-da-query-searchgenre.md) →
