---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Categoria"
aula: 5
titulo: "Interface do repositório de Categoria"
duracao: "05:51"
status: transcrita
conteudo_id: 11391
video_id: "eef09df5-79da-49c1-a709-07977999d2b9"
temas: []
---

# Interface do repositório de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Categoria](f337-m03-agregado-de-categoria.md)

← [Criação da entidade Categoria](../m03-agregado-de-categoria/f337-m03-a04-criacao-da-entidade-categoria.md) · [Criação da Fixture para os use cases de Categoria](../m03-agregado-de-categoria/f337-m03-a06-criacao-da-fixture-para-os-use-cases-de-categoria.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos criar o repositório, a interface para o repositório de categoria, nós iremos criar primeiramente o repositório genérico, em seguida nós iremos criar a interface específica do repositório de categoria que simplesmente irá implementar o repositório genérico, tá bom? Então vamos lá, primeira coisa que nós precisamos fazer é adicionar uma nova pasta, opa, cliquei aqui no botão errado, deixa eu ir novamente em Add, New Folder, e essa pasta será chamada Repositories, nós iremos adicionar uma outra pasta aqui dentro chamada DTOs, e aqui nós vamos colocar aquelas classes pessoal que vamos auxiliar com a paginação e a pesquisa das entidades de forma geral, nós iremos aqui então adicionar uma interface na pasta Repositories, essa interface se chamará IRepository, beleza, será a nossa interface genérica, e bom, ali no microserviço do administrador nós tínhamos aquela classe que nos auxiliava bastante, uma classe abstrata chamada AggregateRoot, porém aqui nós não estaremos utilizando ela, porque nós não temos necessidade, então nós vamos simplesmente colocar um tipo genérico aqui, que será uma classe, uma classe genérica, será um ReferenceType genérico, nós vamos ter um método que vai retornar uma task, que é um método assíncrono chamado SaveAsync, onde nós iremos passar a nossa entidade, nós iremos também passar um CancellationToken, e aqui você já pode observar que nós criamos um método SaveAsync, que ele será responsável tanto pela criação quanto pela atualização, nós não teremos mais essa diferenciação entre criação e atualização, tá bom,

**[01:42]** lembrando que pela API o usuário ele não fará operações de escrita, ele fará operações somente de leitura, porém nós precisamos de ter esses métodos aqui no nosso repositório, porque nós iremos receber os eventos de atualização das entidades lá do microserviço do administrador, e nós precisamos invocar esses métodos aqui do repositório, tá bom, nós iremos ter aqui também um outro método que vai retornar um T, que será o GetAsync, porque nós estamos trabalhando com o método assíncrono, e nós teremos aqui um Guide, porque nós sabemos que todas as nossas entidades elas possuem um Guide como chave primária, e nós teremos aqui um CancellationToken, beleza, e nós teremos também um DeleteAsync, da mesma forma né, opa, coloquei aqui o Async de forma incorreta, nós vamos receber o Id e o CancellationToken.

**[02:37]** E agora pessoal, nós precisamos de ter um método para busca, nós precisamos de permitir que o usuário faça uma busca, faça uma pesquisa pelo título, por exemplo, de um filme, e também que ele possa fazer paginação e ordenação, é por isso que nós precisamos aí de criar algumas, criar algumas classes que vamos auxiliar com esse input e o output do método de pesquisa, tá, primeiramente eu vou definir aqui o método Search, deixa eu copiar a definição dele e colar aqui para dar mais uma olhada, a ideia dele aqui é que nós retornemos uma Task com o Result sendo um SearchOutput, com as informações de paginação e o dado em si, e também um Input aqui com as preferências do usuário, com o que o usuário está pedindo, com qual a página, ou com qual o termo de busca, com qual a ordenação, e assim por diante, beleza, nós temos um erro aqui porque nós não definimos essas classes, nós iremos defini-las justamente na pasta DTOs, como nós temos isso lá no microserviço do administrador, eu vou copiar essas classes, tá, então se vocês tiverem o microserviço aí à mão, do administrador, naveguem até a pasta de domínio, né, o repositório do, na verdade o projeto de domínio, até a pasta Seedwork, até SearchableRepository, e ali nós teremos quatro arquivos, nós estamos interessados simplesmente em SearchInput, SearchOrder e SearchOutput, beleza, eu vou copiar, vou trazer esses arquivos aqui para a pasta DTOs, e aqui nós podemos ver o SearchInput, que recebe um Page, um PerPage, o Search, o OrderBy e o Order, nós temos o Enum, SearchOrder, e o SearchOutput, que possui as informações de

**[04:19]** metadata, como o CouragePage, PerPage e Total, e os itens em si, e aqui nós não precisamos de ter esse, esse AggregateRoot aqui, né, nós vamos ter simplesmente uma classe genérica, vamos alterar esse T-Aggregate, vamos ver se ele permite refatoração, vamos colocar aqui como sendo um T somente, beleza, salvo, e agora pessoal, vamos fazer aqui um, vamos escolher a opção SyncNamespace, então cliquem com o botão direito no projeto de vocês e deem um SyncNamespace, para que os Namespaces sejam atualizados, tá bom, porque nós chamamos Namespaces diferentes, e agora nós temos os Namespaces corretos para essas classes que nós copiamos, beleza, nós vamos voltar para o IRepository, e agora nós precisamos importar essas Namespaces, vamos remover os Usings, perfeito, nós já temos aqui o nosso repositório genérico, e agora nós iremos criar o repositório específico de categoria, então vamos lá, vamos definir aqui ICategoryRepository, perfeito, será uma interface pública, e essa interface, ela vai implementar IRepository de categoria, perfeito, vamos somente remover esses Usings, beleza, agora nós já temos a nossa interface do repositório definida, e na próxima aula, nós já podemos começar a trabalhar no projeto de aplicação, na camada de Application, vejo vocês lá.

---

← [Criação da entidade Categoria](../m03-agregado-de-categoria/f337-m03-a04-criacao-da-entidade-categoria.md) · [Criação da Fixture para os use cases de Categoria](../m03-agregado-de-categoria/f337-m03-a06-criacao-da-fixture-para-os-use-cases-de-categoria.md) →
