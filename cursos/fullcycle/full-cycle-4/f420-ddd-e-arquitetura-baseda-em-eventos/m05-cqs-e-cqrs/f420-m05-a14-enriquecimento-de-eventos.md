---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 14
titulo: "Enriquecimento de eventos"
duracao: "08:15"
status: transcrita
conteudo_id: 17858
video_id: "63697955-d5f9-4e7c-8782-c245493bf9b8"
temas: []
---

# Enriquecimento de eventos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Atualizando Queries para consultarem o MongoDB](../m05-cqs-e-cqrs/f420-m05-a13-atualizando-queries-para-consultarem-o-mongodb.md) · [Entendendo o padrão Outbox](../m05-cqs-e-cqrs/f420-m05-a15-entendendo-o-padrao-outbox.md) →

## Transcrição

**[00:00]** Pessoal, uma necessidade muito comum é nós precisarmos alimentar o nosso banco de dados de leitura com informações vindas de outros bounded contexts. Então, vamos imaginar o seguinte, nós estamos trabalhando aqui no contexto de reservas. Quando nós criamos uma reserva, nós referenciamos o hotel através do seu ID. Uma vez que nós não gerenciamos o agregado de hotel dentro desse BoundedContext, hotel faz parte de um outro BoundedContext, então nós salvamos somente o ID. E beleza, isso daqui é suficiente para nós. Porém, de repente, surge a necessidade de nós exibirmos o nome do hotel no endpoint de listagem e no endpoint de detalhes daquela reserva. Às vezes vai ser importante para o usuário visualizar essas informações na tela.

**[00:46]** Bom, nesse caso, nós poderíamos pensar primeiro, em alterar esses dois endpoints de listagem de reserva para, depois de acessar as informações da reserva no Mongo, fazer uma chamada HTTP ou de RPC para o outro bounded context. Porém, essa é uma péssima ideia, já que nós estamos acoplando dois bounded contexts e nós estamos atrapalhando bastante a performance da nossa aplicação. Então, nós otimizamos o lado da leitura. Estamos utilizando aqui um banco de dados NoSQL, desnormalizado, justamente para facilitar a leitura e deixá-la mais performática, mas de repente a gente vai lá e coloca uma chamada HTTP ou gRPC. Então não faz sentido nós fazermos isso, nós vamos prejudicar aqui a performance da nossa aplicação. Bom, então o ideal seria nós termos a informação do nome do hotel dentro do banco de dados de leitura.

**[01:37]** Beleza, então esse daqui é um ponto que nós já concordamos aqui que é ter a informação do nome do hotel dentro desse banco de dados. Nós poderíamos, aqui dentro desse consumidor, no momento de nós salvarmos a reserva, nós poderíamos chamar esse serviço de Catálogo de Hotéis e consultar essas informações. Perfeito, nós poderíamos fazer isso sem nenhum problema. A questão é que nós estamos novamente acoplando esses dois serviços. Se acontecer de o meu outro bounded context ficar indisponível... Eu não vou atualizar as informações da reserva, portanto, a minha reserva vai estar indisponível no banco de dados de leitura e eu vou ter que trabalhar aqui com rituais e pode ser que demore até que esse serviço aqui seja restabelecido.

**[02:23]** Um outro problema é o problema de nós criarmos a reserva. Quando nós criamos a reserva, o nome do hotel era 1. Porém, ao tentarmos atualizar aqui o banco de dados de leitura, o nome do hotel foi alterado e aí nós teríamos uma informação divergente. Claro que isso daqui seria uma exceção, um caso mais raro, porém muitas vezes isso pode ser um problema. Um outro cenário aqui possível seria na nossa camada de aplicação, ao criarmos uma reserva, nós poderíamos fazer essa chamada no momento da criação da reserva e ao emitir o evento de integração, Então nós emitimos aqui o evento de integração dentro de um Event Handler, nós temos o Event Handler aqui, o Reservation Created, nós colocaríamos essa informação, a informação do nome do hotel aqui dentro desse evento de integração.

**[03:17]** É uma opção também, porém novamente nós estamos acoplando, porém acoplamos... em um outro momento, nós acoplamos no momento de fato da criação da reserva. Se não conseguirmos acessar o nome do hotel, nós não criamos a reserva. Se nós conseguirmos acessar, beleza, nós teremos o nome do hotel exatamente no momento, da forma como ele era no momento da criação da reserva. Então, essas são opções válidas e nós temos a melhor opção, na minha opinião, que seria a de nós criarmos aqui um outro consumidor, independente, separado de todos esses outros aqui, que simplesmente ouve os eventos de alteração de hotel, ou criação de hotel. Então sempre que um hotel é criado ou alterado, nós iremos obter essa informação, podemos salvar aqui em uma outra collection, por exemplo, aqui do MongoDB, e sempre que nós tivermos uma nova reserva, basta nós consultarmos essa outra collection, para obter a informação atualizada do hotel.

**[04:20]** Então, são opções possíveis. E essa segunda opção que eu dei, essa última opção, melhor dizendo, ela é possível de ser feita através de CDC. Então, eu acho que é uma das opções mais interessantes. Porém, eu fiz uma implementação aqui onde eu enriqueço essas informações utilizando essa abordagem. Então, eu faço uma consulta aqui de forma síncrona no meu... no contexto de catálogo, nesse Catalog Hotel Service. Esse Catalog Hotel Service aqui, ele está implementado dentro de um projeto que eu chamei de adapters. Então, esses adapters aqui, eles servem como se fosse uma camada de anti-corrupção. Então, nós conseguimos aqui nos comunicar com outro bounded context, com outro módulo, sem corromper as outras camadas aqui do bounded context de reservas.

**[05:15]** Beleza? Então, eu vou deixar essa implementação para que você dê uma olhada, para que você entenda, mas é bem simples, nós podemos inclusive passar por ela. Observe aqui o nosso serviço, ele simplesmente chama o mediator, passando esse catch até o input. Como é um monolito, é muito simples, nós conseguimos aqui trabalhar em memória no mesmo processo, porém, se fosse um microserviço, se nós estivéssemos trabalhando com microserviços, nós teríamos aqui uma chamada, provavelmente HTTP ou... de RPC, e nós retornamos todas as informações do hotel, para isso eu criei aqui esse model, né, esse hotel info, com várias informações, mas precisamos aqui somente do nome. Nós temos a interface, beleza, temos aqui o nosso consumidor, que eu já havia mostrado, temos a atualização do model com o novo campo, o hotel name, e temos também aqui o registro do nosso service, né.

**[06:12]** A Catalog Hotel Service. Então, uma implementação bem simples. E agora, com essa informação disponível, nós podemos atualizar aqui as nossas queries. Então, Nós podemos ir aqui até a data. Aqui nos nossos data access objects. Nós montamos aqui o nosso reservation result. Então, vamos alterar aqui o reservation result para além de hotel ID, nós termos aqui também hotel name. Eu imagino que muitos testes aqui vão... Vão falhar. Aqui nós criamos um. Na verdade, nós podemos fazer o seguinte. Então só para que eu não tenha muitos problemas aqui. Eu vou colocar hotel name aqui no final. E vou deixar com um valor default aqui de no. Beleza. Então, nós podemos agora fazer o seguinte. Aqui no to reservation result.

**[07:01]** Nós teremos aqui um novo campo. Que vai ser justamente. O hotel name. Aqui no nosso model. Lembre-se que esse. Esse model aqui é diferente do que está lá no consumer, por isso que eu tenho que alterar ele aqui também. E agora basta eu passar hotel name aqui. E eu acho que é isso, tá? Eu acho que agora nós já temos aqui a informação do nome do hotel. Então, vamos testar. Eu vou subir a aplicação. Vamos colocar ela para rodar. Eu estou aqui já com todos os containers que eu preciso de pé. Então, tudo certo aqui. Vamos só aguardar aqui. a aplicação compile e esteja disponível para nós. Já estou aqui com o Swagger aberto, agora nós iremos criar uma nova reserva, então temos algumas informações aqui que eu já havia preparado, vamos executar, reserva criada, já temos o ID, nós vamos agora consultar aqui o endpoint de detalhes, para nós verificarmos se nós já temos todas as informações dessa reserva, incluindo o nome do hotel. Então, ao salvar, nós temos aqui o hotel name, Grande Hotel Plaza.

**[08:07]** Então, dessa forma, nós estamos enriquecendo o nosso banco de dados de leitura com informações vindas de outros bounded contexts.

---

← [Atualizando Queries para consultarem o MongoDB](../m05-cqs-e-cqrs/f420-m05-a13-atualizando-queries-para-consultarem-o-mongodb.md) · [Entendendo o padrão Outbox](../m05-cqs-e-cqrs/f420-m05-a15-entendendo-o-padrao-outbox.md) →
