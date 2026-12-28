---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Categoria"
aula: 5
titulo: "Teste do evento de criação de registro"
duracao: "05:19"
status: transcrita
conteudo_id: 11835
video_id: "fa8118d3-b227-44cd-b3d5-93ba3404600b"
temas: []
---

# Teste do evento de criação de registro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Categoria](f337-m08-cdc-agregado-de-categoria.md)

← [Criação da Fixture](../m08-cdc-agregado-de-categoria/f337-m08-a04-criacao-da-fixture.md) · [Teste do evento de atualização de registro](../m08-cdc-agregado-de-categoria/f337-m08-a06-teste-do-evento-de-atualizacao-de-registro.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós iremos criar o nosso primeiro cenário de teste para o consumidor. Nós iremos testar o que acontece na nossa aplicação quando nós recebermos um evento de criação de um registro, ou seja, quando o Kafka nos entregar uma mensagem dizendo que foi criado um novo registro lá na tabela de categorias no banco de dados do Admin do Catalogo de Vídeos, beleza? Então vamos lá, vamos criar aqui uma nova classe na pasta categoria, nós vamos criar uma classe chamada CategoryConsumerTest e essa classe aqui ela fará parte de uma CollectionFeature, então nós vamos definir aqui Collection e o nome da Collection será o nome da própria Feature, né? CategoryConsumerTestFeature Dessa forma nós podemos definir aqui uma propriedade privada do tipo CategoryConsumerTestFeature, que nós chamaremos de Feature, e nós iremos receber essa instância através do construtor, tá? Então eu vou gerar aqui um construtor e beleza, além disso nós não podemos esquecer que essa classe ela precisa ser Disposable, porque no método dispose nós precisamos excluir todos os documentos lá do Elasticsearch, então vamos lá, vamos implementar este método e agora nós podemos simplesmente vir aqui, chamar Feature.DeleteAll Dessa forma, qualquer documento criado lá no índice de categorias no Elasticsearch será excluído. Beleza, agora chegou a hora de nós definirmos o nosso método e o nome desse método será o seguinte, será primeiro um método público que retorna uma Task e será CategoryEventsWhenOperationIsCreatedSavesCategory ou seja, nós vamos testar o CategoryEvents e quando a operação for de

**[01:42]** criação ele deve salvar uma categoria. Ótimo, vamos definir aqui o Fact e o Trait, referenciando o nome do próprio método, o Trait será E2E, de End-to-End Consumers e será para a categoria, tá, aqui eu não vou diferenciar se é para salvar ou excluir ou atualizar, porque nós vamos criar todos esses cenários dentro dessa mesma classe, tá, nós vamos ter um único cenário para cada um desses tipos de eventos, beleza, então vamos manter dessa forma aqui e a primeira coisa que nós precisamos fazer, claro, é criar uma mensagem com a operação de criação e publicar essa mensagem lá no Kafka, então vamos lá, var message é igual a fixture e buildValidMessage, que é o método que nós criamos na aula anterior e aqui nós vamos passar o C, que é a operação de criação, tá, pode ser uma mensagem qualquer, nós não precisamos criar uma mensagem baseado no model pré-criado, né, nós vamos chamar essa sobrecarga aqui deste método, onde nós passamos simplesmente a operação, e agora nós vamos de fato publicar a mensagem, então nós vamos aqui chamar fixture.publishMessageAsync passando message, beleza, e nós vamos esperar aqui um tempo, eu vou definir como 2 segundos, tá, porém se você perceber que esse tempo não é ideal, que o seu consumidor ele não termina de processar essa mensagem em 2 segundos, você pode aumentar esse tempo, tá, nos testes que eu fiz aqui 2 segundos foi suficiente, então vou dar um taskDelay aqui 2000, e agora nós vamos fazer as validações dessa mensagem, né, e aqui para nos ajudar, para nós não tomarmos muito tempo, vamos dar uma olhada aqui no saveCategoryTest, que nós criamos

**[03:26]** para os testes do nosso GraphQL, e nós temos um método saveCategory, quando o input é válido, ele deve persistir a categoria, nós podemos verificar aqui que os Asserts, eles são exatamente aquilo que nós precisamos, tá, nós vamos utilizar Asserts bem parecidos com esses aqui, então eu vou copiar da linha 29 até a linha 38, que a partir do momento em que ele busca o documento salvo lá no Elasticsearch e faz as validações de cada uma das propriedades, eu vou copiar, vou adicionar aqui, este Elastic Client, nós podemos obter a partir da fixture, Elastic Client, nós precisamos aqui de importar o CategoryModel, e aqui no lugar de Input, nós faremos o seguinte, eu vou criar uma variável Input, e esse Input, ele será o MessagePayloadAfter, lembrando que quando é um evento de criação, somente o After que vem populado, tá, o Before, ele vem como Null, então nós vamos considerar o nosso Input como sendo a propriedade After, beleza, bom, aqui embaixo nós temos uma chamada ao DateTime, aqui eu vou colocar só Date, tá, para que a gente não faça a validação do horário, tá, para que a gente faça simplesmente a validação da data em si, porque sempre tem ali uma questão de UTC, de conversão, então a gente não precisa entrar muito em detalhes sobre isso, a gente só basta verificar se a data de fato está correta e não o horário, e beleza, aqui para dar uma melhoradinha, eu vou só renomear esse Input para Category, tá, vou colocar Category aqui, já foi

**[05:07]** renomeado, e beleza, esse daqui é o nosso teste para o evento de criação de um registro, para quando nós recebermos este evento no nosso consumidor. Eu espero que você esteja gostando, e nós nos vemos na nossa próxima aula.

---

← [Criação da Fixture](../m08-cdc-agregado-de-categoria/f337-m08-a04-criacao-da-fixture.md) · [Teste do evento de atualização de registro](../m08-cdc-agregado-de-categoria/f337-m08-a06-teste-do-evento-de-atualizacao-de-registro.md) →
