---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Gênero"
aula: 5
titulo: "Implementação do SaveGenre"
duracao: "06:38"
status: transcrita
conteudo_id: 12022
video_id: "af90b156-e338-43d0-902d-c06739abf66e"
temas: []
---

# Implementação do SaveGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Gênero](f337-m10-gateway-de-genero.md)

← [Testes de Integração do SaveGenre](../m10-gateway-de-genero/f337-m10-a04-testes-de-integracao-do-savegenre.md) · [Testes de Integração do DeleteGenre](../m10-gateway-de-genero/f337-m10-a06-testes-de-integracao-do-deletegenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e agora que nós já temos os testes criados para o SaveGenry, nós podemos partir para a implementação do repositório. Então, dentro do projeto infra.data.es nós vamos criar aqui um novo repositório com o nome genry-repository e essa classe, ela implementa a genry-repository. Vamos utilizar aqui o próprio Hider para nos ajudar com a implementação. Nós precisamos do client do Elasticsearch, então nós vamos definir aqui um private read-only iElasticClient, daremos o nome de client e vamos criar um construtor para nós recebermos essa instância. Constructor, beleza. Aqui dentro do ch5, nós precisamos transformar a nossa entidade, que vem do nosso domínio, no model para ser enviado ao banco de dados, ao Elasticsearch. Então, nós vamos criar aqui um model e nós podemos dar um new no gênero, mas eu prefiro criar um método auxiliar estático aqui dentro do genry-model, que será o seguinte, será um método público, estático, que vai nos retornar um genry-model e o nome desse método será fromEntity. Então, nós vamos receber aqui um genry e nós vamos instanciar esse genry-model. Então, vamos lá, dar um new genry-model, onde nós vamos passar o id, que vem de genry.id, name, que vem de genry.name, isActive, que vem de genry.isActive, createdAt, também, genry.createdAt, e agora nós precisamos aqui fazer um map da nossa lista de categorias. Então,

**[01:43]** categories é igual a genry.categories.select, e aqui nós podemos criar um construtor, mas eu vou manter dessa forma aqui, para a gente não ter nenhum problema quando nós estivermos utilizando o Elastic Client, que o Elastic Client, ele vai transformar o nosso documento em instâncias desse genry-model. Então, acho que se nós tivermos um construtor aqui público, mas com parâmetros, se não tivermos um construtor público sem parâmetros, a gente vai ter algum problema. Então, para evitar qualquer coisa, eu vou utilizar dessa forma aqui mesmo, criando uma instanciação da seguinte maneira, new genry-category-model, e aqui nós passamos o id, c.id, e o name, c.name.

**[02:37]** Beleza, vamos colocar aqui um ponto e vírgula, vamos dar uma olhada em qual entidade nós estamos recebendo, porque nós estamos, nós precisamos converter para uma lista, né, faz sentido, toList, e perfeito, nós já temos aqui a nossa conversão de uma entity, um genry, para um genry-model. Agora, nós podemos aqui no nosso repositório, chamar genry-model.fromEntity, passando a nossa entidade, nós vamos dar agora um await aqui, e vamos chamar o nosso client., bom, para que a gente tenha um await, nós não podemos esquecer do async, né, client.save, deixa eu só confirmar aqui, na verdade é índex, né, índex-document, índex-document-async, nós vamos passar o tipo, que é o tipo genry-model, e nós vamos passar aqui entity, e passar também o cancelation-token. Na verdade, nós precisamos passar o model, né, nós transformamos o entity em um model, e aqui por inferência, nós já temos que o .NET sabe que esse cara aqui é um genry-model, né, então nós podemos remover aqui, e beleza, já temos o save-async. Vamos executar os nossos testes, para isso nós precisamos de ter rodando no Docker o .NET Search, no meu caso já estou com ele rodando, vou até aqui os testes de integração, vou abrir save-genry, e vou executar. Vamos executar, run all.

**[04:20]** E nós temos aqui um erro, e esse erro daqui é uma falha de mapeamento, tá, ele não pode obter aqui o nome do campo, NashPropertyDescriptor, bom, esse problema existe com certeza no mapeamento das categorias relacionadas ao gênero, então vamos dar uma olhada aqui no mapeamento, dentro do ElasticSearchIndex, não, ServiceRegistration, né, dentro do ServiceRegistration, na verdade nós não temos esse mapeamento, né, então vamos colocar aqui um default mapping for, e genryModel, né, genryModel, beleza, agora o nome do índice ele vem aqui de genry, e o id vai ser a propriedade id mesmo, sem nenhum segredo. Vamos aproveitar também e já adicionar a injeção de dependência para iGenryRepository e genryRepository. Agora nós vamos dar uma olhada também no mapeamento que nós colocamos para os nossos testes, então vamos dar uma olhada aqui no nosso genryTestFixture, e nós temos o createGenryIndexAsync, e se nós observarmos aqui com atenção, no nested genryCategoryModel, nós não colocamos qual propriedade que representa essa lista de categorias, né, em nenhum lugar aqui nós temos que esse genryCategoryModel aqui, ele está na propriedade categores do nosso model, então nós esquecemos dessa parte aqui, eu me esqueci, né, claro, eu vou colocar .name, vou colocar aqui genry, e vou colocar genryCategories, dessa

**[06:03]** forma eu estou dizendo explicitamente que o campo categories, que ele vai mapear para um campo com o nome categories com o c minúsculo, ele é do tipo genryCategoryModel e segue esse mapeamento aqui. Então, eu acho que agora a gente não vai ter mais nenhum problema, acho que sim, deixa eu voltar aqui no save genryTest e executar novamente, run all, está demorando um pouquinho, é um bom sinal, e agora sim, os nossos dois cenários executaram com sucesso. Eu espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Testes de Integração do SaveGenre](../m10-gateway-de-genero/f337-m10-a04-testes-de-integracao-do-savegenre.md) · [Testes de Integração do DeleteGenre](../m10-gateway-de-genero/f337-m10-a06-testes-de-integracao-do-deletegenre.md) →
