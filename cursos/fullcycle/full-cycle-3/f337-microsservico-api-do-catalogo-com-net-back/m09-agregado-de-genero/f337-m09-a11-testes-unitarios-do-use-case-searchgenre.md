---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 11
titulo: "Testes unitários do use case SearchGenre"
duracao: "08:58"
status: transcrita
conteudo_id: 12016
video_id: "f50591e9-f42a-4633-9817-7df1bcc91c68"
temas: []
---

# Testes unitários do use case SearchGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Implementação do use case DeleteGenre](../m09-agregado-de-genero/f337-m09-a10-implementacao-do-use-case-deletegenre.md) · [Implementação do use case SearchGenre](../m09-agregado-de-genero/f337-m09-a12-implementacao-do-use-case-searchgenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós vamos criar o teste unitário do Search Genre. Eu disse teste unitário porque nós teremos um único teste, tá? Nós não vamos trabalhar mais no cenário porque esse daqui também é um use case bem simples, e nós vamos seguir a mesma lógica que nós seguimos para o Search Category, tá? Vamos aqui primeiramente criar a nossa classe, a classe de testes. Essa classe terá o nome Search, Genre, Use Case e Teste, beleza? E como eu já adiantei, nós vamos utilizar a mesma lógica que nós utilizamos para o Category. Então, vamos dar uma olhada aqui no Search Category Teste, onde nós temos o seguinte, tá? Nós temos aqui um único método, um único cenário, e realiza os seguintes passos, né?

**[00:45]** Nós temos a primeira obtenção de um mock do nosso repositório. Em seguida, nós criamos uma lista de categorias, tá? Essa lista de categorias aqui são categorias do nosso domínio. E por que nós precisamos de categoria do domínio? Porque nós precisamos de setar o nosso mock do repositório para retornar uma lista dessas categorias. O repositório sempre retorna objetos do domínio, tá? Nós criamos também aqui um input, utilizando um método criado lá na nossa feature. Nós setamos o Expected Query Result, do tipo Search Output. Esse Search Output é o tipo que o nosso repositório retorna. Então, ele vai retornar aqui as informações de paginação, e vai retornar, claro, a lista de categorias de acordo com os resultados da pesquisa.

**[01:31]** Aqui nós setamos o nosso repositório, tá? Sempre que for chamado Search Async, com qualquer argumento, vai retornar uma task com esse Expected Query Result. Logo em seguida, nós criamos uma instância do nosso Use Case, e fazemos a chamada do Use Case, utilizando o método handle, passando o input que nós criamos, e um Cancellation Token None. E logo em seguida, nós temos a parte de verificações, né? Então, o nosso output deve ser diferente de nulo, as nossas informações de paginação devem corresponder ao que o usuário enviou como parâmetro, e por fim, o nosso Items, ele deve ser equivalente às categorias que nós criamos aqui, tá? Novamente, esse BeEquivalentTo do Fluent Assertions, ele verifica dois objetos que podem ser de tipos diferentes, aqui no nosso caso são listas de tipos diferentes, tá?

**[02:24]** Mas ele vai validar as propriedades. Então, de acordo com o nome das propriedades, ele valida se os objetos são equivalentes. Nós temos aqui em seguida uma verificação bastante importante, que é o seguinte, olha, o meu repositório, ele deve ter sido chamado uma vez, o método chamado deve ser o SearchAsync, e os argumentos passados devem ser exatamente esses, tá? Dessa forma, nós garantimos que nós, de fato, estamos invocando o nosso repositório com as propriedades corretas, com os parâmetros corretos. Beleza? A lógica vai ser exatamente a mesma para o nosso Search Genuine. Portanto, para facilitar a nossa vida, vamos copiar aqui toda essa implementação, tá? Vamos copiar. Vamos ajustar primeiramente aqui o construtor. A nossa feature agora, ela será o Search Genuine Use Case Test Feature.

**[03:13]** Então, vamos ajustar, deixa eu importar aqui, beleza. Vamos receber esse mesmo cara como parâmetro no nosso construtor. Não podemos nos esquecer de definir aqui a nossa collection, tá? Vamos dizer que esse test faz parte da collection com o nome Search Genuine Use Case Test Feature. Aqui nós vamos ter aqui o mesmo nome de método. E para facilitar, vamos copiar a categoria e vamos substituir. Então, sempre que nós tivermos categoria aqui no nosso código, nós queremos substituir por Genuine. Vamos dar um Replace All. Beleza? Nós não temos um Get Search Input aqui na nossa feature. Vamos dar uma olhada aqui. Temos, né? Temos já esse cara aqui. Vamos verificar por que nós não estamos, nós temos esse erro.

**[04:00]** Get. Vamos navegar aqui de novo. Ah, sim, estava comentado, né? Então, deixa eu descomentar aqui. Get Search Input. Nós, claro, não temos o Search Genuine Input ainda. Porém, ele será exatamente dessa forma. Nós teremos essas propriedades, Page Per Page, Search Order By Order. Então, quando nós criarmos, nós já não teremos mais esse erro. Beleza, nós vamos se tornar aqui um Search Output de Domain Entity Genuine. Porém, nós precisamos criar esse alias. Então, vamos lá. FC CodeFlix Catalog. Application, né? Application Use Cases Genuine. Na verdade, não é Application, né? Nós estamos falando aqui do Domain Entity.

**[04:45]** Então, vamos até Domain Entity. Já vamos aproveitar e criar também para o Use Case. Então, vamos ter aqui um novo alias. Using. Use Case vai ser igual a FC CodeFlix Catalog. Agora sim, Application. Depois Use Cases. Depois Genuine. Depois Search Genuine. Vamos importar aqui o Search Output. Perfeito. Nós ainda não temos o nosso Use Case, claro. Então, vai ter esse erro mesmo. Nós estamos chamando aqui o nosso Use Case com os parâmetros. Vamos só renomear esse Categories agora para Genuines. Ótimo. Agora nós temos aqui as verificações, tá? Items.

**[05:30]** O repositório também deve ter sido chamado com o Search Async. Lembrando que esse repositório aqui, ele vem da nossa Feature, Genuine Use Case Dash Feature, que cria o mock para a Genuine Repository, claro. Agora, nós precisamos nos atentar a um seguinte fator. Que é o relacionamento de gênero com categoria, tá? Para parte de categorias, nós não tivemos nenhum problema. Nós conseguimos utilizar esse BeEquivalentTo sem nenhum problema. Porém, para gêneros, nós teremos um problema, tá? Porque nós esperamos que esse Use Case, ele retorne um Output que contém as informações do gênero, contém as informações de categorias. Porém, somente o ID e o nome, tá?

**[06:15]** E categorias contém mais informações. Se nós olharmos aqui no nosso domínio, vamos navegar até a pasta Entity, Genuine. Nós temos aqui o relacionamento Categories, tá? Uma lista de categoria. E nós vamos ter aqui Name, Description, IsActive, CreatedAt e o ID. Porém, o que nos interessa para o retorno do Use Case é somente o ID e o Name. Então, quando nós utilizamos o BeEquivalentTo, ele vai validar todas as propriedades. Se um objeto não possui exatamente as mesmas propriedades que o outro objeto que está sendo utilizado para comparação, esse método vai retornar um erro, tá? Essa chamada vai retornar um erro. Então, nós precisamos ajustar isso. E para que a gente ajuste isso, uma das formas que eu pensei foi o seguinte. Vamos criar aqui uma nova variável, que será o ExpectedOutput.

**[07:06]** Então, isso daqui vai ser exatamente o que nós esperamos que o nosso Use Case retorne. E no nosso caso, nós teremos o seguinte. Nós queremos que o nosso Use Case retorne a lista de gêneros. Porém, esses gêneros devem estar, vamos dizer assim, envelopados. Eles devem estar contidos dentro de um Search Output. Então, vamos aqui utilizar o método Select, que cria uma projeção. Vamos selecionar aqui cada um dos gêneros. E vamos criar um objeto anônimo mesmo, tá? E aqui nós esperamos o seguinte. Esse objeto, ele tem o ID do gênero, ele tem o nome do gênero, ele tem também a data de criação do gênero, CreatedAt. Ele indica se esse gênero está ou não ativo. Então, IsActive. IsActive.

**[07:52]** E nós também precisamos das nossas categorias, né? Daqui que está o segredo. Então, vamos definir aqui Categories. Será o seguinte. Genuine, Categories. Vamos utilizar o Select novamente. E para cada categoria, nós vamos projetar o ID. Vamos lá. Category. ID. E Category. Name. Perfeito. Dessa forma, nós já temos aqui o nosso ExpectedOutput. E ao invés de nós utilizarmos esse BeEquivalentToGenerals, nós vamos utilizar BeEquivalentToExpectedOutput. Nós poderíamos criar um for aqui e verificar a propriedade de propriedade, mas aí nós teríamos que ficar buscando qual que é o gênero daquela iteração ocorrente e assim por diante. Então, eu acho que dessa forma aqui a gente diminui um pouco de complexidade e nós temos o código um pouco mais limpo, tá?

**[08:43]** Na próxima aula nós vamos implementar para que esses testes aqui eles passam, né? Eles passem. Na verdade, esse único teste passe. Eu espero que você esteja gostando. E nós nos vemos na nossa próxima aula.

---

← [Implementação do use case DeleteGenre](../m09-agregado-de-genero/f337-m09-a10-implementacao-do-use-case-deletegenre.md) · [Implementação do use case SearchGenre](../m09-agregado-de-genero/f337-m09-a12-implementacao-do-use-case-searchgenre.md) →
