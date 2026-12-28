---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 8
titulo: "Testes de integração do use case GetGenresByIds"
duracao: "08:29"
status: transcrita
conteudo_id: 12325
video_id: "de94c696-040a-4dc6-80d3-af1b3d1652de"
temas: []
---

# Testes de integração do use case GetGenresByIds

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Implementação do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a07-implementacao-do-use-case-getgenresbyids.md) · [Implementando GetGenresByIds no repositório](../m11-api-graphql-genero/f337-m11-a09-implementando-getgenresbyids-no-repositorio.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora basta nós implementarmos o método que nós adicionamos ao nosso repositório. Porém para isso nós precisamos primeiro criar os nossos testes de integração. Então nós vamos aqui no projeto de testes de integração adicionar um novo repositório abaixo da pasta genry. E esse repositório será o repositório getGenrysByIds seguindo o mesmo padrão. Nós vamos ter aqui uma única classe. Nós teremos a classe getGenrysByIdsTeste. Nós não precisamos de uma feature específica para essa classe. Nós vamos lembrar, claro, de implementar o nosso idisposable. idisposable. Nós teremos aqui a nossa feature. E a nossa feature será a feature genérica, a feature genérica para genry, que é a feature genry-test-feature.

**[00:49]** Vamos colocar aqui collection name of genry-test-feature, genry-test-feature, perfeito. Vamos declarar esse cara aqui como uma propriedade privada read-only, feature. Nós vamos criar aqui o nosso construtor, que a gente receba a feature como parâmetro. E nós teremos o método dispose. Isso, beleza. Implementamos aqui o dispose. E aqui, ao invés de darmos o dispose na nossa feature, nós precisamos, na verdade, chamar o método deleteAll para excluir todos os documentos do Elasticsearch. Nós teremos aqui o único caso de teste.

**[01:34]** Vamos fazer o seguinte, vamos pegar os testes que nós criamos, os testes unitários que nós criamos para esse mesmo use case, para a gente ter os mesmos cenários. Então, vamos até application, genry, getgenrysbyids, vamos copiar tudo aqui, beleza. Vamos definir aqui. E nós vamos só pegar o exemplo dos facts e traits, para nós não termos nada inconsistente. Então, deixa eu pegar aqui o trait correto. A diferença aqui vai ser que nós estaremos trabalhando no getgenrysbyids. Vamos ajustar aqui o nome. E beleza, temos um erro aqui. Ah sim, é porque, deixa eu verificar, nós estamos criando uma classe onde o nome do teste é o mesmo. Deixa eu verificar qual é a padrão que nós estamos seguindo. Vamos seguir esse mesmo padrão aqui, onde nós colocamos o nome do método que está sendo testado, getgenrysbyids, ou da operação do use case quando recebe um input válido. Então, vamos colocar aqui a validInput, returns genrys.

**[02:58]** Returns genrys. Beleza, agora nós não temos mais esse problema. Agora vamos começar as alterações que nós precisamos fazer aqui. Primeiro que nós não precisamos de um mock do nosso repositório. Nós precisamos de uma lista de gêneros para ser adicionada ao Elasticsearch, para que a gente consiga consultar esses caras. Porém, o método que nós precisamos adicionar é getgenrymodellist, que nos retorna uma lista de genrymodel. E aí sim, nós podemos adicionar esses caras lá no Elasticsearch. Para isso, nós vamos precisar do nosso client. Então, eu vou declarar aqui elastic-client. Nós vamos obter esse cara a partir do mediator. E agora nós podemos adicionar. Então, vamos dar um index. Index many. Many async, onde nós passamos os nossos genrys.

**[03:52]** Nós vamos dar um await aqui, porque essa operação é assíncrona. Beleza, já temos a lista de gêneros lá no Elasticsearch. Logo em seguida, nós precisamos obter ou selecionar quais são os gêneros que nós desejamos obter a partir da nossa busca. E aqui nós não precisamos fazer essa projeção, porque o nosso genrymodel possui exatamente a mesma estrutura do nosso genrymodeloutput. Então, nós não precisamos fazer essa projeção para comparar. Nós vamos fazer o seguinte. Eu vou remover aqui e vou criar um array, onde nós teremos genrys na posição 3 e genrys na posição 5. Esses daqui são os gêneros com os quais nós vamos trabalhar. Nós vamos selecionar os ids desse expected output e nós esperamos que sejam retornados exatamente os gêneros no índice 3 e no índice 5.

**[04:46]** Beleza, aqui ids é exatamente a mesma coisa. Nós não precisamos configurar um mock de repositório. Nós estamos trabalhando com mocks aqui. Vamos gerar um alias para o nosso use case. Então, vamos colocar aqui use case, é igual a fsecodeflixcatalog application use cases genry get genrys by ids. Perfeito. Aqui nós não precisamos, na verdade, de instanciar o nosso use case. Deixa eu verificar aqui. Eu acho que nós estamos fazendo a nossa chamada a partir do mediator.

**[05:32]** Ah, sim, nós fazemos a partir do mediator. Então, nós podemos fazer o seguinte. Nós podemos copiar esse trecho de código aqui. Eu vou substituir. Perfeito, deixa eu importar o que falta. Então, ao invés de nós instanciarmos o nosso use case e fazermos a chamada diretamente através do use case, nós obtemos uma instância do mediator através do nosso service provider e nós utilizamos esse mediator para fazer a nossa chamada. Dessa forma, nós inclusive garantimos que a configuração do nosso container de gestão de dependência do nosso service provider está funcionando perfeitamente. Então, essa daqui é uma abordagem, inclusive, bem melhor. Nós precisamos do seguinte. Nós também utilizamos aqui, geralmente.

**[06:18]** Deixa eu verificar aqui. Acho que é só isso, né. Por enquanto é só isso na parte do nosso arrange. Agora nós vamos para a parte do act. Então, nós teremos aqui um output. E nós vamos obter esse output a partir de uma chamada ao mediator. Nós vamos dar um send, passando a nossa lista, o nosso input. Então, eu posso colocar aqui, na verdade, o input. Vamos colocar aqui o input. Vai ser igual a get ou use case, né. new use case.getGemsByIdsInputs, passando os nossos IDs. Agora sim, nós podemos obter esse input, passar aqui e chamar o cancelationToken.none.

**[07:06]** Já temos a nossa chamada. Aqui, nós esperamos que o nosso output seja exatamente equivalente ao expected output. Relembrando, esse cara aqui é uma lista com dois dos nossos gêneros. Esses gêneros aqui, eles são do tipo general model, que possuem as mesmas propriedades que general model output. É por isso que nós conseguimos utilizar o beEquivalentTo sem fazer nenhuma projeção para nós compararmos simplesmente algumas propriedades específicas. Nós vamos agora remover aqui essa verificação do repositório, já que nós não estamos trabalhando com o mock do repositório. E eu acho que é isso. Então, só repassando, nós obtemos o nosso Elastic Client. Em seguida, nós geramos uma lista de gêneros. Nós indexamos essa lista de gêneros. Nós selecionamos os gêneros com os quais nós vamos trabalhar.

**[07:53]** Nós selecionamos os IDs, ou seja, nós fazemos uma projeção dos IDs a partir dessa lista expected output. Nós criamos o input a partir desses IDs. Obtemos o Service Provider. Obtemos o Mediator. Em seguida, nós chamamos o nosso SDK através do Mediator e comparamos se o output corresponde ao nosso expected output. E é isso. Eu acho que nós não temos nada faltando aqui. Nós vamos implementar o repositório na próxima aula. Vamos executar e vamos verificar se tudo está funcionando corretamente. Eu espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Implementação do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a07-implementacao-do-use-case-getgenresbyids.md) · [Implementando GetGenresByIds no repositório](../m11-api-graphql-genero/f337-m11-a09-implementando-getgenresbyids-no-repositorio.md) →
