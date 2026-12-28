---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 2
titulo: "Criação de fixture para testes unitários"
duracao: "06:02"
status: transcrita
conteudo_id: 12719
video_id: "ba0824fe-795e-4b99-b6c9-6d3743354b93"
temas: []
---

# Criação de fixture para testes unitários

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Introdução](../m18-agregado-de-video/f337-m18-a01-introducao.md) · [Testes unitários da entidade de Video](../m18-agregado-de-video/f337-m18-a03-testes-unitarios-da-entidade-de-video.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e nessa aula nós começaremos a trabalhar com os testes unitários da entidade de vídeo. Para isso, primeiramente nós criaremos uma classe que nos auxiliará com a criação das instâncias e dos dados que nós precisamos gerar para executar os nossos testes. Portanto, nós criaremos a classe VideoDataGenerator dentro do nosso projeto de testes compartilhado. Logo em seguida, nós iremos também criar uma fixture para expor esse DataGenerator e para nós colocarmos ali qualquer outro método adicional que nós precisarmos para os nossos testes. Então vamos lá, primeiramente nós criaremos essa nova classe, essa classe VideoDataGenerator. Essa classe precisa estender DataGeneratorBase, é uma classe que já foi criada anteriormente e que nos fornece aqui o nosso faker.

**[00:49]** Além disso, temos o método adicional GetRandomBoolean, caso a gente precise de um valor aleatório booleano. Certo? Então vamos voltar aqui no nosso vídeo DataGenerator. E nós já criamos DataGenerator várias vezes no decorrer deste curso e no decorrer também do curso do Admin do Catálogo de Vídeos. Portanto, eu vou simplesmente copiar aqui a definição de alguns métodos que nos auxiliarão. E esses métodos são os seguintes. Nós vamos ter um método para gerar um título válido, outro para gerar uma descrição válida, para gerar um ano de lançamento válido, para gerar também uma duração válida. Nós teremos um método para gerar uma URL. Então esse método aqui, inclusive, se eu não me engano ele é um método novo que nós não tínhamos lá no Admin do Catálogo, mas nós estamos pegando aqui do faker.internet.urlwithpath.

**[01:40]** Nós temos também um método getRandomRating. Esse rating aqui seria a classificação indicativa do nosso filme e vai ser o enum que nós ainda criaremos. Por isso que nós temos esse erro aqui de importação. E nós temos também um novo método que é o método getValidMedias. Então, conforme eu comentei no anterior, nós teremos um novo ValueObject para nós colocarmos todas as mídias de um filme. Então nós vamos trabalhar aqui simplesmente com a URL dessas mídias. Nós não vamos fazer o gerenciamento de status, de processamento e nada do tipo. O que nos interessa é simplesmente a URL final de cada uma das mídias. É por isso que nós vamos ter esse ValueObject com esses cinco tipos específicos de mídia. É por isso que nós temos aqui esse newMidias com essas cinco propriedades, com esses cinco argumentos aqui dentro do construtor.

**[02:29]** Nós temos esses métodos auxiliares, mas o método que mais nos interessa mesmo é o método que gera um vídeo. Que cria uma instância de vídeo. Então nós temos aqui o nosso método getValidVideo utilizando todos esses métodos que nós criamos. Além do nosso GuideNewGuide para gerar aqui um novo ID para esse vídeo, um ID aleatório. E também uma data de criação aqui de acordo com a data atual. Então o nosso DataGenerator já está pronto. Eu vou fechar essa classe e por algum motivo essa classe ficou linkada aqui no projeto de testes em 2nd. Então eu vou remover esse link. Deixa eu excluir o link aqui. A classe continua certinha. Agora eu vou abrir o projeto de testes unitários.

**[03:15]** E dentro da pasta Domain, antes nós teremos aqui um novo diretório, que será o diretório vídeo. Acabei criando aqui na classe errada, então deixa eu ajustar aqui para a classe certa. E aqui dentro de vídeo nós teremos a nossa vídeo ficha. Essa classe aqui nós não vamos estender nada, nós não precisamos estender de nenhuma outra classe aqui. Nós não temos uma classe base para ela. Acabei gerando aqui um outro link, então deixa eu excluir aqui esse outro link. Depois eu vou tentar identificar o porquê desses links estarem sendo gerados aqui. Temos aqui a vídeo ficha e nós iremos nesse primeiro momento criar uma instância desse Data Generator que nós acabamos de criar.

**[04:03]** Então vamos importar ele aqui. Importado. E nós iremos criar um método, só para simplificar um pouco a nossa vida, para nós não precisarmos expor esse Data Generator publicamente. Que é o método getValueDeVideo, que simplesmente faz uma chamada a esse método getValueDeVideo lá do nosso Data Generator. Nós iremos também criar aqui mais três propriedades, mais três Data Generators, que são os Data Generators para Categorias, Gêneros e Cast Member. Depois nós vamos ver se nós precisamos expor esses Data Generators publicamente, ou se basta nós adicionarmos alguns métodos aqui, que vão nos auxiliar a gerar essas categorias e esses gêneros e Cast Members.

**[04:51]** Lembrando que nós relacionamos cada um dos nossos vídeos com uma lista de categorias, uma lista de gêneros e uma lista de Cast Members, mas esse relacionamento não é obrigatório. Então, nós podemos relacionar, é um relacionamento de um para muitos. Na verdade, muitos para muitos, já que um vídeo se relaciona com muitas categorias, por exemplo, e uma categoria pode se relacionar com vários vídeos. Beleza? Então, essa daqui é a base para os nossos testes. Uma última coisa que nós podemos colocar aqui, seria a nossa Collection Definition. Então, nós podemos deixar a nossa Collection Definition aqui. Inclusive, nós colocamos Vídeo Fixture, eu acho que é melhor nós renomearmos essa classe para Vídeo Teste Fixture.

**[05:40]** Beleza? Fica mais de acordo com o padrão que nós temos seguido. E aqui nós temos a nossa Vídeo Teste Fixture Collection. E quando nós referenciarmos a nossa Collection lá no nosso projeto de testes, nós não teremos mais nenhum erro. E dessa forma, nós finalizamos essa aula, nós já criamos a base para os nossos testes. E os testes, de fato, nós criaremos na nossa próxima aula. Eu espero que você tenha gostado. Vejo você lá!

---

← [Introdução](../m18-agregado-de-video/f337-m18-a01-introducao.md) · [Testes unitários da entidade de Video](../m18-agregado-de-video/f337-m18-a03-testes-unitarios-da-entidade-de-video.md) →
