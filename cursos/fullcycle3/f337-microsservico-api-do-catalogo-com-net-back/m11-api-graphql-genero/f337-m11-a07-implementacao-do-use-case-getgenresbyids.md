---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 7
titulo: "Implementação do use case GetGenresByIds"
duracao: "07:24"
status: transcrita
conteudo_id: 12324
video_id: "37328582-db3f-4afe-a8df-2625c261df6a"
temas: []
---

# Implementação do use case GetGenresByIds

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Testes unitários do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a06-testes-unitarios-do-use-case-getgenresbyids.md) · [Testes de integração do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a08-testes-de-integracao-do-use-case-getgenresbyids.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e o objetivo dessa aula é nós criarmos a implementação do use case GetGeneriesByIDs, para que o teste que nós criamos na aula anterior passe. Bom, antes de nós começarmos a implementação, eu verifiquei aqui que um dos nossos testes, o SearchGeneryUseCaseTeste, agora tem um erro de compilação, algo que não tinha antes. E o motivo disso é porque nós refatoramos esse GetGeneryList, que agora retorna um iList, antes era uma lista, e por isso nós não temos uma conversão implícita aqui para ReadOnlyList. O nosso SearchOutput espera um iReadOnlyList. Então é por isso que nós precisamos aqui no Generies colocar um AsReadOnly, por exemplo, ou ToList. Se nós colocarmos qualquer um dos dois, nós vamos obter o mesmo resultado.

**[00:47]** Então eu vou deixar aqui como ToList, porque antes esse GetGeneryList retornava uma lista. Beleza, já corrigimos aqui o SearchGeneryUseCaseTeste. E agora nós vamos trabalhar no nosso projeto de aplicação. Deixa eu fechar aqui, ajustar. Aplicação, nós iremos criar um novo diretório aqui dentro de Genery. Teremos aqui agora o diretório GetGeneriesByIDs. Teremos aquelas três classes, ou aqueles três arquivos que nós sempre temos. O primeiro deles seria o nosso input, que é o GetGeneriesByIDsInput. E aqui nós já vamos colocar esse cara implementando um IRequest, onde ele vai retornar um IEnumerable de GeneryModelOutput.

**[01:34]** Beleza. Nós já podemos colocar também aqui as propriedades. Nós vamos ter um IEnumerable de Guide. Deixa eu pegar aqui. Chamado IDs. Temos os IDs e nós podemos criar um construtor para essa classe, para facilitar um pouco a nossa vida. Para nós conseguimos instanciar esse cara do lado de fora. Aqui nós estamos deixando esse ID como ReadOnly, por isso que nós precisamos desse construtor. Já temos o nosso input, agora nós podemos criar a nossa interface. IGetGeneriesByIDs, que agora será uma interface. E aqui, como sempre, nós teremos um IRequestHandler, onde o input é GetGeneriesByIDsInput, que nós acabamos de criar, e o retorno vai ser o nosso IEnumerable de GeneryModelOutput.

**[02:28]** Perfeito. E por fim, nós precisamos criar a nossa implementação. Então, GetGeneriesByIDs. E aqui nós vamos implementar a interface que nós acabamos de criar. IGetGeneriesByIDs. Vamos implementar aqui um método. O que nós precisamos dentro dessa classe é do nosso repositório, então nós teremos aqui um PrivateReadOnly. IGeneryRepository. Vamos chamar de Repository. E nós vamos criar um construtor para nós recebermos a instância desse repositório. E aqui nós teremos também um método bastante simples. O método rendo é um método simples. Nós primeiro precisamos fazer uma chamada ao nosso repositório, onde nós vamos obter a nossa lista de gêneros.

**[03:15]** Então nós teremos aqui um método, uma chamada a um método assíncrono, e é por isso que eu vou deixar esse método como assíncrono também. Então nós vamos colocar await, repository, e nós teremos um novo método que nós ainda não colocamos na nossa interface, mas que nós vamos colocar daqui a pouco. GetGeneriesByIDsAssync. Perfeito. Nós teremos aqui o nosso Request.IDs e nós vamos passar o nosso CancellationToken. Agora que nós temos os gêneros, nós precisamos transformar esses gêneros em uma lista de GeneryModelOutput, que é o que o nosso UseCase retorna. Então nós teremos aqui o Return, Generies, Select, e nós podemos fazer o seguinte. Genery vai ser igual a GeneryModelOutput, fromGenery, passando Genery.

**[04:08]** Mas para simplificar, nós podemos fazer simplesmente, podemos passar simplesmente como parâmetro a própria função fromGenery. E no fim nós vamos dar um toList. Beleza? Vamos implementar esse cara lá no nosso repositório? Na verdade não vamos implementar, vamos declarar na interface, porque na próxima aula nós iremos criar os testes de integração e em seguida nós vamos implementar. Então vamos criar esse método lá dentro. Aqui nós esperamos que seja retornado uma task de IEnumerable de Genery. Perfeito. Aqui os parâmetros são exatamente esses mesmos, tá? Request.IDs, podemos colocar aqui ID somente e CancellationToken. Vamos voltar agora, nós já não temos mais nenhum erro de compilação.

**[04:54]** Vamos fechar aqui, vamos voltar no nosso... Ah, nós precisamos colocar uma implementação aqui no nosso repositório, né? Para nós não termos esse erro. Então nós vamos simplesmente declarar este método, porém vamos deixar aqui lançando uma exceção, por enquanto. Nós vamos ir até os nossos testes unitários. Eu acho que tem alguns ajustes aqui que nós precisamos fazer. Acabou tendo uns typos aqui. Async, né? Vamos colocar aqui Async. Beleza? Agora nós já não temos mais erro. Este should aqui precisa ter o FloatAssertions implementado. Aqui nós temos um erro, né? O que que ele não está reclamando aqui de algo? Que nós estamos retornando o quê?

**[05:41]** Returns... Bom, esse método ele retorna um IEnumerable de Genery. Então está certo, né? Não deveria estar errado. Esse Generies aqui é do tipo IList de Genery. Ah, nós podemos colocar aqui como um AsEnumerable. Isso. Precisamos deixar ele de forma explícita como um AsEnumerable. Aqui nós precisamos instanciar o nosso input. Então vamos deixar aqui como GetGeneriesByIdsInput. Nós precisamos importar aqui... Ou precisamos, na verdade, declarar o nosso alias, né? Porque ele está dentro de uma namespace que gera um conflito com outras namespaces. Então nós colocamos esse alias aqui. E agora nós precisamos ajustar também o nome do nosso método no repositório.

**[06:29]** Eu acho que é isso, né? Nós temos esse ExpectedOutput aqui. Ele está reclamando porque nós podemos colocar um ToList. Nós não precisamos considerar ele como um IEnumerable. Ele reclama de possíveis múltiplas enumerações. Então nós colocamos um ToList para ele já enumerar e transformar em uma lista. Ids eu acho que é a mesma coisa. Então vamos transformar aqui em uma lista também. Só para nós não termos esses warnings. E é isso. Eu acho que agora nós já não temos mais nenhum erro, né? Na verdade, deixa eu abrir de novo aqui e executar a partir dessa própria classe. Nós vamos executar toda a classe para verificar se agora os nossos testes ou o teste que nós criamos está passando. Beleza. Está passando, vamos executar todos os testes unitários, né?

**[07:14]** Para garantir. E beleza. Todos os 28 testes unitários que nós criamos até aqui estão passando perfeitamente. Espero que você tenha gostado e nós nos vemos na nossa próxima aula.

---

← [Testes unitários do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a06-testes-unitarios-do-use-case-getgenresbyids.md) · [Testes de integração do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a08-testes-de-integracao-do-use-case-getgenresbyids.md) →
