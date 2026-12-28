---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 12
titulo: "Implementação do use case SearchGenre"
duracao: "06:29"
status: transcrita
conteudo_id: 12017
video_id: "4d923167-46fa-4f14-9630-a045c2a6bd99"
temas: []
---

# Implementação do use case SearchGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Testes unitários do use case SearchGenre](../m09-agregado-de-genero/f337-m09-a11-testes-unitarios-do-use-case-searchgenre.md) · [Introdução ao módulo e criação do índice de Gêneros](../m10-gateway-de-genero/f337-m10-a01-introducao-ao-modulo-e-criacao-do-indice-de.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós vamos criar a implementação do User Case Search Genry, fazendo assim com que os nossos testes passem. Então vamos adicionar um novo diretório na pasta Genry aqui do projeto Application. E esse diretório será o diretório Search Genry. Nós teremos aqui dentro três arquivos. O primeiro deles é a nossa classe de input. Opa, deixa eu colocar aqui de novo. Class será Search Genry Input. Nós teremos também a nossa interface. Então vamos defini-la aqui, que será a ISearchGenry. E teremos a implementação dessa interface. Então vamos criar uma classe com o nome SearchGenry. Beleza! Vamos trabalhar agora na classe de input. Nós vamos estender aqui a classe SearchGenry. Deixa eu só verificar aqui. Na verdade é SearchListInput. Vamos colocar SearchListInput. Nós importamos aqui da pasta common. Então se nós darmos uma olhada aqui, nós temos page per page, enfim, todas as informações de paginação e busca. Nós vamos também implementar IRequest do mediator. E nesse caso nós esperamos que o RequestHandler, que recebe esse input como parâmetro, retorne como output o SearchListOutput de GenryModelOutput. Perfeito! Nós vamos precisar aqui somente implementar o nosso construtor, tá? Então vamos aqui ajustar as quebras de linha. Vamos também definir alguns valores de full. Deixa eu copiar, que faz mais sentido. Eu acho que a gente consegue mais rápido se eu

**[01:43]** copiar aqui. Beleza! Nós teremos o page igual a 1, per page 20, o search e o order by vazios e a ordem será ascendente por padrão, tá? Esses daqui são os valores de full. Porém, claro, o usuário pode customizar da forma como ele quiser. Vamos agora trabalhar aqui no SearchGenry na interface. E essa interface, ela precisa implementar IRequestHandler e os tipos de input e output são o seguinte. O tipo de input que nós queremos agora, que é o SearchGenryInput e nós teremos também o SearchListOutput de GenryModelOutput. Perfeito! Nós vamos trabalhar por fim na implementação dessa interface. Então vamos lá. Vamos colocar aqui que esse cara, ele implementa o ISearchGenry. Vamos criar a implementação. Beleza! E nós precisamos do nosso repositório. Então eu já vou copiar aqui a declaração dessa propriedade privada e o recebimento dela através do construtor. Deixa eu importar o GenryRepository, a namespace desse repositório. Agora vamos trabalhar no nosso handle. A primeira coisa que nós precisamos fazer é transformar o nosso request, o nosso SearchGenryInput, num tipo que o nosso repositório está esperando. E é por isso que nós temos aqui nesse cara, vamos dar uma olhada no SearchListOutput, nós temos o ToSearchInput, que retorna o SearchInput, que é justamente o que o nosso repositório espera receber. Então, bem simples. Vamos aqui definir o SearchInput, que será

**[03:24]** igual a RequestToSearchInput. Em seguida, nós podemos obter a lista de gêneros do repositório. Nós vamos utilizar o Await, já que nós estamos trabalhando num método assíncrono, e nós vamos chamar aqui o RepositorySearchAsync, passando o SearchInput e o CancellationToken. Beleza! Agora com essa lista de gêneros em mãos, nós conseguimos transformar essa lista no retorno esperado por esse UseCase. Na verdade, isso não é uma lista, é um SearchOutput, e dentro do SearchOutput nós temos a lista de gêneros de fato. Vamos dar um Return new SearchListOutput, beleza, e nós vamos passar aqui os parâmetros do construtor. Seriam GenrysCurrentPage, GenrysPerPage, GenrysTotal, e nós teremos também GenrysItems. Nós vamos aqui utilizar o Select, e nós vamos utilizar o método do GenryModelOutput from Genry, e vamos dar um ToList. Dessa forma, nós estamos aqui obtendo, opa, é ToList, não ToString.

**[04:40]** ToList, perfeito, não temos mais nenhum erro, e o que nós estamos fazendo aqui é transformando a nossa lista de categorias no GenryModelOutput. Beleza, nós não temos mais nenhum erro aqui de compilação, eu acho que é isso, mas nós precisamos verificar se está funcionando conforme nós esperamos. Então, nós vamos executar os nossos testes. Vamos dar uma olhada aqui, nós ainda temos alguns erros de compilação, vamos primeiro navegar até a nossa Feature, vamos importar a namespace do nosso Input, ótimo, nós temos aqui um erro, deixa eu verificar o que é, na verdade é um Warning, dizendo que essa Feature nunca foi usada mais, nós vamos ignorar esse Warning, porque a instanciação é realizada pelo nosso XUnit. Nós temos um outro erro aqui, primeiro nós temos um ponto e vírgula que não deveria estar aqui, e agora nós temos também que importar a namespace do Fluent Assertions, e agora sim, não temos mais nenhum problema de compilação. E vamos executar esse teste, né, então deixa eu rodar aqui, Run, nosso projeto está funcionando, vamos esperar que a execução aconteça, e nós temos um erro, né, vamos dar uma olhada no que que pode ser. Ah sim, claro, nós precisamos de criar uma Collection Definition, então vamos até a nossa Feature, nós não temos nenhuma Collection Definition aqui, vamos pegar algum exemplo de algum outro lugar, vamos voltar para a nossa SearchGeneReuseCaseTestFeature, vamos ajustar os nomes, tá, vamos diferenciar aqui o nome da nossa Feature corretamente, e agora sim, agora imagina que nós não teremos mais nenhum problema. Vamos rodar novamente, e o nosso teste rodou com sucesso. Eu espero que você tenha gostado,

**[06:25]** eu espero que você tenha aprendido bastante neste módulo, e nós nos vemos no módulo seguinte.

---

← [Testes unitários do use case SearchGenre](../m09-agregado-de-genero/f337-m09-a11-testes-unitarios-do-use-case-searchgenre.md) · [Introdução ao módulo e criação do índice de Gêneros](../m10-gateway-de-genero/f337-m10-a01-introducao-ao-modulo-e-criacao-do-indice-de.md) →
