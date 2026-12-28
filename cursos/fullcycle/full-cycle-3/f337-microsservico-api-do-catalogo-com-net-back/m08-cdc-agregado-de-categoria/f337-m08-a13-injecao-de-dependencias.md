---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Categoria"
aula: 13
titulo: "Injeção de dependências"
duracao: "03:43"
status: transcrita
conteudo_id: 11843
video_id: "8171ba4f-48c5-416d-ac7a-4e01e6cd310e"
temas: []
---

# Injeção de dependências

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Categoria](f337-m08-cdc-agregado-de-categoria.md)

← [Criação dos Json Converters](../m08-cdc-agregado-de-categoria/f337-m08-a12-criacao-dos-json-converters.md) · [Atualização do docker compose de testes](../m08-cdc-agregado-de-categoria/f337-m08-a14-atualizacao-do-docker-compose-de-testes.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora que nós já temos o nosso consumidor criado, nós precisamos expor esse serviço para que a nossa API injete esse consumidor como HostedService, tá? Então vamos lá, nós iremos criar uma nova classe aqui dentro do messaging, tá? E o nome dessa classe, deixa eu só pegar ela aqui, será ServiceRegistrationExtensions, onde nós iremos registrar todos os serviços associados aos nossos consumidores, tá? Tudo que nós formos expor aqui do projeto de messaging será exposto através de métodos dessa classe. Essa classe, ela será estática, tá? Porque nós teremos aqui métodos de extensão e nós iremos adicionar um novo método, que será o método que retorna o IServiceCollection chamado AddConsumers. Como é um método de extensão, nós iremos ter aqui o This, IServiceCollection, Services e nós vamos usar também de uma instância de IConfiguration, tá? E por que nós precisamos dessa instância de IConfiguration? Porque nós precisamos registrar o nosso KafkaConfigurations como um Option, né? Na verdade, KafkaConfiguration foi a classe que nós criamos para acessar todas as configurações relacionadas ao Kafka. Nós iremos dar um Services, AddOptions, nós vamos passar aqui o tipo do nosso Options, que é um KafkaConfiguration, beleza? E nós vamos adicionar que esse cara aqui vai fazer um Bind com o nosso Configuration, GetSection e nós vamos colocar aqui KafkaConsumers, que é o nome da nossa sessão que nós temos aqui dentro do nosso WebSet. Na verdade, eu acho que não é

**[01:41]** KafkaConsumers mais, né? Deixa eu verificar aqui. É KafkaConfiguration, tá? Na verdade, nós alteramos esse cara. Então, KafkaConfiguration é o nome da nossa sessão. Eu acho que a gente nem precisa desse Configuration aqui. Deixa eu verificar o seguinte. Bind, eu acho que nós temos aqui um BindConfiguration, que, deixa eu ver se ele recebe uma String. Nós temos aqui, né, o ConfigSectionPath. Então, eu acho que basta nós passarmos aqui o nome da sessão como uma String. Vamos testar dessa forma aqui, beleza? E aqui nós já não precisamos nem desse Configuration tá? Nós passarmos aqui. Vai funcionar? Acredito que sim, tá? Nós vamos testar isso. E nós vamos retornar o nosso Services, porém, vamos dar aqui um AddHostedService, informando o nosso, a nossa classe, né? O categoria Consumer.

**[02:37]** E aí, beleza. Agora, nós já temos aqui o nosso método AddConsumer, que, na verdade, seria melhor se fosse AddConsumers, tá? Onde nós fazemos o registro do Kafka Configuration como Options, e nós fazemos o Bind das configurações com a sessão Kafka Configuration no nosso AppSettings. Beleza? Deixa eu só remover esse Using, que nós não precisamos mais. E agora, aqui dentro do nosso projeto de API, dentro de Program, nós vamos adicionar esse cara aqui dentro, tá? Nós vamos colocar aqui o AddConsumers. Mas, antes, nós precisamos adicionar referência ao nosso projeto, tá? Então, deixa eu vir aqui em Dependencies e adicionar uma referência a InfraMessaging. Beleza? Agora, vamos verificar aqui se nós temos esse cara AddConsumers. Beleza? E tudo certo, né? Nós não temos nenhum erro aqui de compilação. Para garantir, vamos dar um Build na Solution.

**[03:29]** Temos alguns Warnings, mas o Build aconteceu com sucesso. E é isso. A intenção da aula de hoje era essa mesmo. E, na próxima aula, nós vamos trabalhar no nosso Docker Compose de testes para, enfim, executar os nossos testes. Beijo você lá!

---

← [Criação dos Json Converters](../m08-cdc-agregado-de-categoria/f337-m08-a12-criacao-dos-json-converters.md) · [Atualização do docker compose de testes](../m08-cdc-agregado-de-categoria/f337-m08-a14-atualizacao-do-docker-compose-de-testes.md) →
