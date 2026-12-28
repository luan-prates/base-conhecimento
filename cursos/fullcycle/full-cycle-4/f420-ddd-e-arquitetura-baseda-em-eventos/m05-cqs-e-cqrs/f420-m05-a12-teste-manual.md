---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 12
titulo: "Teste Manual"
duracao: "09:33"
status: transcrita
conteudo_id: 17856
video_id: "17b2b25a-1827-4d5a-aefa-45933afd12a8"
temas: []
---

# Teste Manual

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Usando MongoDB como BD de leitura](../m05-cqs-e-cqrs/f420-m05-a11-usando-mongodb-como-bd-de-leitura.md) · [Atualizando Queries para consultarem o MongoDB](../m05-cqs-e-cqrs/f420-m05-a13-atualizando-queries-para-consultarem-o-mongodb.md) →

## Transcrição

**[00:00]** Pessoal, nossa aplicação já está basicamente pronta para o nosso primeiro teste. O que falta aqui é nós registrarmos os serviços que nós criamos e também prepararmos o nosso ambiente, né? Instalarmos aqui o MongoDB. Claro que nós vamos utilizar o Mongo, né? Nós vamos rodar o Mongo no Docker. Então vamos lá. Eu já preparei tudo aqui para que a gente não perca tempo. Lembre-se que tudo o que eu fiz, tudo o que eu tenho feito no decorrer das aulas está disponível no repositório e você pode acessar pelo commit. Então a cada aula eu faço o commit com o número da aula, com o assunto da aula, para que você consiga identificar ali facilmente. Bom, eu registrei os consumidores, então observe, nós tínhamos somente esse Payment Status Change Consumer, agora nós temos esses outros três.

**[00:45]** Eu faço o registro através do IBus Registration Configurator, que é parte ali daquele pacote de Mass Transit que nós estamos utilizando aqui. Além disso, eu configurei também o nosso Mongo Client. Para isso, eu criei um arquivo de séries, de configurações. Observe, nós temos essa classe aqui que tem o connection string e o database name. Nós temos aqui alguns valores padrão, porque se nós não tivermos essas informações no nosso configuration, ou seja, lá no AppSeries, no arquivo de configurações, se nós não tivermos, nós conseguimos aqui utilizar as configurações padrão default para trabalhar localhost. Eu também adiciono o Mongo Client aqui em .NET. Esse client é thread-safe, por isso nós podemos adicioná-lo como singleton.

**[01:33]** Observe que eu estou utilizando a connection string do nosso MongoDB Settings. Eu também faço a adição do nosso Mongo Database. Então eu obtenho aqui esse database a partir do Mongo Client e utilizando o database name do Mongo Settings. E com isso eu consigo registrar também os nossos read store. Então eu mapeio aqui a interface com a implementação, e como eu fiz a adição do Mongo Database aqui no meu Service Collection Extensions, eu consigo acessá-lo aqui sem nenhum problema. O próprio container de injeção de dependências injeta para mim essa instância. Bom, falamos aqui dos serviços, agora nós daremos uma olhada aqui no nosso Docker Compose, porque eu adicionei o MongoDB e o Mongo Express.

**[02:21]** Aqui eu não coloquei nenhum usuário, nenhuma senha, por isso que na nossa connection string nós colocamos somente a porta, localhost e a porta. E nós temos aqui também o Mongo Express, que vai ser o client que nós iremos utilizar para facilitar a visualização dos registros. Bom, observe também que eu mapeei o volume, tá? Esse Mongo init aqui, que é um diretório. E dentro desse diretório, eu tenho o arquivo init-mongo.js, que é um arquivo de inicialização. Então, no momento em que o meu container sobe, Nós criamos a coleção Inventory e criamos os índices. Observe aqui, Eu tenho esses três índices, poderíamos criar outros se fosse necessário, Mas eu já deixei aqui o arquivo preparado para vocês utilizarem.

**[03:08]** E criamos também o reservation com vários outros índices. Então, o nosso MongoDB já está pronto. Rodar aqui o Docker Compose e você já vai ter tudo preparado. Eu também fiz o seguinte, Eu criei aqui um arquivo bash com os comandos para adicionar uma nova migration, Caso seja necessário. Então, Para nós evoluirmos o banco de dados, à medida que nós precisarmos adicionar campos, Tabelas, fazer qualquer alteração no esquema, Eu estou utilizando aqui o migrations do Entity Framework. Então, eu tenho um comando aqui, Que me permite criar uma migração quando eu altero qualquer coisa no esquema, E um comando que aplica essas alterações no banco de dados. Então, se você precisar, da primeira vez que você estiver rodando localmente, Você pode executar esse arquivo, aqui precisa setar essa variável de ambiente, E depois fazer a atualização do banco de dados.

**[04:05]** Esse daqui que está comentado, você vai só... Somente executar caso você precise criar uma nova migration. Inclusive, aqui, você vai colocar o nome da sua migração. Então, beleza. Esse daqui é só para que você consiga atualizar o banco de dados localhost. E também para facilitar os nossos testes, Uma coisa que eu fiz foi, aqui no meu Shared Infrastructure, Eu criei um seed data, tá? Então, eu tenho essa classe aqui, DbSeeder, Que cria alguns registros para nós testarmos. Então, Ele cria aqui um... um hotel, com esse ID, Nós criamos também RoomType, então eu tenho aqui somente um RoomType, Eu chamei aqui de Standard Room, Com o mesmo ID para facilitar, a mesma coisa para Guest, o mesmo ID aqui, Nós também criamos os RoomTypeInventories, Então, referenciando esses mesmos registros que nós já havíamos criado, Nós fazemos a criação desses registros, e também RoomTypeRates, que são as taxas Os preços para cada tipo de quarto em cada hotel. Então, Teremos um banco de dados aqui também Com informações suficientes para nós testarmos.

**[05:16]** E eu acho que é isso. Então, eu tenho todas essas alterações aqui, Consumer Registration, já vimos, já vimos o Docker Compose, DB Seeder, melhor dizendo. Temos aqui um novo pacote que eu precisei instalar. Aqui no meu DbContext, eu chamo o SeedData, Que é aquele método com a inserção de todas as informações de teste. Beleza, esse snapshot é criado quando nós aplicamos a migração, Criamos a migração. Já vimos o InitMongo, O InventoryReadStore, já vimos. MongoDB Series, já vimos. Claro, precisamos chamar aquele AddMongoDB Read, Database aqui que nós configuramos, Então esse método aqui precisa ser chamado no nosso Startup, no startup do projeto, Então está aqui, beleza, vimos essa parte aqui também e esse arquivo nós já vimos, Então tudo que está aqui nós já repassamos. E eu acho que é isso.

**[06:14]** Nós estamos prontos aqui para testar, Eu já coloquei os nossos containers para serem executados. E a aplicação também já está sendo executada. Então, vamos dar uma olhada aqui. Primeiro, no nosso Mongo, tá? Observe que eu já tenho aqui o banco de dados criado, o Hotel Reservation. E eu já tenho também essas duas collections, né? Inventory, observe, não tem nenhum registro. E nós temos também Reservations, também nenhum registro. Agora, nós iremos criar aqui a nossa primeira reserva. Então, Vamos testar. Eu já tenho aqui... um payload de testes preparado. Lembre-se que eu criei aqueles registros de teste com um ID único, e é por isso que é simples, Hotel ID, Type ID, Guest ID, é o mesmo ID.

**[07:03]** Eu estou colocando aqui Start Date como sendo a data de amanhã, até depois de amanhã. Eu crio registros de disponibilidade de taxas para 60 dias. Depois que você roda a sua migração. Você tem 60 dias para fazer os seus testes. Se precisar, depois você cria novos registros. E a quantidade de quartos aqui eu vou colocar como sendo 1. Então, vamos executar. Vamos verificar se vai funcionar aqui corretamente. Nós tivemos um erro. Então, vamos dar uma olhada aqui no que pode ter acontecido. Ah, sim. Olha aqui. Eu não havia aplicado na verdade a minha migração. Eu perdi aqui o meu volume. E depois eu não apliquei. Eu vou até fazer aqui, vou até executar esses comandos agora mesmo.

**[07:49]** Então, deixa eu rodar aqui, deixa eu verificar se por aqui já vai funcionar ou não. E perfeito, já fez aqui a migração. Observe que ele tem várias inserções de registros de acordo com o que nós definimos lá no nosso MongoDB. Perfeito, agora nós vamos conseguir voltar aqui no Swagger, vamos executar novamente e vamos aguardar. Temos aqui o registro criado, já temos um ID e agora nós precisamos verificar se essa informação já está no MongoDB. Lembre-se que a consistência aqui é eventual, então pode haver um certo delay. Perfeito, dei o refresh aqui e agora nós temos o registro já criado com as informações da nossa reserva. Podemos acessá-la aqui para verificar com mais detalhes.

**[08:36]** Beleza, vamos voltar aqui e vamos acessar Inventory. E nós temos aqui também um registro. De disponibilidade, tá? O ideal aqui nesse caso seria nós já termos preenchido essa tabela de Inventory com os registros que nós já temos lá no banco de dados de escrita, tá? Mas isso é algo que nós poderíamos fazer depois, poderia ser até uma tarefa administrativa em produção, nós poderíamos ter ali um sistema admin que já faria, que já salvaria as informações tanto no banco de dados de escrita quanto de leitura, enfim. Essa parte de disponibilidade seria uma parte adicional. O que importa mesmo é a nossa coleção de reservas.

**[09:21]** Então, já vimos que pelo menos a replicação das informações, a transferência dos dados do banco de dados. Escrita para a leitura está funcionando perfeitamente.

---

← [Usando MongoDB como BD de leitura](../m05-cqs-e-cqrs/f420-m05-a11-usando-mongodb-como-bd-de-leitura.md) · [Atualizando Queries para consultarem o MongoDB](../m05-cqs-e-cqrs/f420-m05-a13-atualizando-queries-para-consultarem-o-mongodb.md) →
