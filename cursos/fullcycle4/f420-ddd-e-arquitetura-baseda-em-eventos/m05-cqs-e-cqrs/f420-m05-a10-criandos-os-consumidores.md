---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 10
titulo: "Criandos os consumidores"
duracao: "06:31"
status: transcrita
conteudo_id: 17854
video_id: "fdcf3170-96b8-45ab-84b7-e1301f52801c"
temas: []
---

# Criandos os consumidores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Criando os Event Handlers](../m05-cqs-e-cqrs/f420-m05-a09-criando-os-event-handlers.md) · [Usando MongoDB como BD de leitura](../m05-cqs-e-cqrs/f420-m05-a11-usando-mongodb-como-bd-de-leitura.md) →

## Transcrição

**[00:00]** Chegou a hora de nós criarmos os consumidores para os eventos de integração. Então eu vou fazer uma revisão aqui só para o caso de você estar um pouco confuso com a quantidade de classes, de componentes que nós precisamos criar. De fato, trabalhar com CQRS não é algo simples, não é algo para qualquer projeto. Então nós vimos anteriormente que nós precisamos emitir eventos de domínio quando o nosso domínio sofre qualquer alteração. Esses eventos de domínio, eles são capturados aqui na camada de aplicação pelos... event handlers. E isso acontece de forma síncrona. Então, lembra que nós tínhamos ali o nosso Unit of Work? Deixa eu pegar ele aqui para você, para que você lembre, tá? O nosso Unit of Work, antes de realizar o commit, antes de nós chamarmos aqui o SaveChanges de commit, nós percorremos todos os agregados alterados naquela transação, naquele comando, capturamos, coletamos todos os eventos que foram emitidos.

**[00:54]** Então, fazemos a publicação. O que essa publicação faz aqui é simplesmente chamar os Event Renders, tá? Então, não é uma publicação de eventos de integração, é uma publicação síncrona. Chama e espera a execução do Event Render aqui de forma síncrona. Isso precisa ficar bem claro, tá? Agora, o que nós fazemos aqui na maioria desses Event Renders, foi o que nós fizemos na aula anterior, aqui nós temos algumas lógicas, né, nesse Event Render aqui, porém na maioria deles nós estamos... emitindo eventos de integração. E esses eventos, eles são processados de forma assíncrona. Então, geralmente, os consumidores vão rodar aí em um outro processo, a partir de um processo worker, tá? Então, a diferença é essa, entre o evento de domínio e eventos de integração. Esse evento de integração, eles servem para nós, geralmente, notificarmos outros Bounded Contexts de que algo aconteceu.

**[01:47]** Ou então, aqui no nosso caso, serve para nós notificarmos o nosso próprio contexto de que o banco de dados de leitura agora precisa ser atualizado, precisa ser sincronizado. É por isso que os consumidores que nós criaremos estão aqui dentro do projeto Consumers, que faz parte do módulo de reservas, certo? Então, nós iremos trabalhar agora nesses consumidores. E o que esses consumidores farão é o seguinte. Nós iremos obter esses eventos, capturar esses eventos e salvar no MongoDB. O MongoDB vai ser o banco que nós utilizaremos para leitura. Então, é algo bem simples, não possui lógica de negócio. Basicamente, é nós capturarmos o evento e salvá-lo lá no Mongo. Apesar que depois nós iremos enriquecer um pouco esses eventos, mas veremos isso um pouquinho mais adiante. Então, antes de fato nós criarmos os consumidores...

**[02:41]** Vamos criar os Models, os Models serão utilizados para nós salvarmos as informações no banco de dados. Então, vamos começar criando o diretório Models, e agora o nosso primeiro Model é o Reservation Model. Aqui nós teremos basicamente as mesmas propriedades que nós já recebemos lá no nosso evento, mas nós temos aqui algumas annotations para permitir que nós trabalhemos com o MongoDB. Nós precisamos fazer a instalação do pacote, tá? Então... Deixa eu aqui instalar o pacote do MongoDB. Beleza, pacote instalado aqui. Agora nós já não temos mais nenhum problema com essas annotations. Aqui nós estamos simplesmente dizendo que esses campos do tipo GUID, na verdade, eles são do tipo string. Eles serão salvos como string. E nós estamos também indicando qual é o ID dessa collection.

**[03:28]** Nós precisamos, por fim, criar o Inventory Model. Então, nós teremos somente duas collections, né? E, portanto, dois models. Mesma coisa, temos aqui os campos do Inventory Model, que são basicamente os mesmos campos recebidos no evento, com exceção talvez da data de atualização, mas a data de atualização nós podemos setar depois. Deixa eu já colocar aqui Updated At. Deixa eu verificar se nós temos aqui no Reservation. No Reservation nós temos, então adicionei aqui também no Inventory Model. Agora nós vamos criar aqui duas interfaces que vão nos auxiliar. Então eu vou chamar aqui de Store somente. Nós vamos criar Reservation Read Store, que será uma interface para nós acessarmos o Mongo.

**[04:14]** Nós não temos que manipular diretamente no consumidor, então vamos criar essa interface. Nós teremos dois métodos aqui, um para criar e atualizar e um para atualizar o status somente. Vamos importar aqui o Reservation Model, beleza. E nós precisamos de um também para Inventory. Só que aqui nós teremos um único método. Nós teremos aqui o Create or Update Inventory. E agora sim nós conseguimos trabalhar nos consumidores. Nós não iremos implementar essas interfaces nessa aula, porém nós já conseguimos utilizar essa abstração. O primeiro consumidor será o ReservationCreatedConsumer. Então nós vamos capturar aqui os eventos de criação da reserva. E é algo bem simples na verdade. O que nós precisamos fazer...

**[05:00]** utilizar essa interface que nós criamos para salvar o nosso reservation model. Então nós recebemos aqui a mensagem, observe que eu estou recebendo a instância de IReservationReadStore por injeção de dependência, essa classe ela implementa IConsumer de reservation created, então essa daqui é uma interface que o pacote de event bus que eu utilizo disponibiliza para nós criarmos os nossos consumidores, e aqui eu tenho o método consume, que recebe esse consume context de reservation created. Aqui nós acessamos a nossa mensagem, então fazemos um mapeamento para o reservation model, colocamos o status de forma hardcoded mesmo, com pending, porque eu sei que a reserva acabou de ser criada. E chamamos o nosso store para persistir este registro, esse reservation model.

**[05:48]** Bom, os outros consumidores vão seguir a mesma lógica, então temos aqui Reservation Status Changed Consumer e ele vai persistir aqui a informação chamando o Update Reservation Status Async. Observe que é um pouco mais simples, nós recebemos diretamente aqui os campos que serão atualizados, na verdade o único campo que é o campo de status e esse daqui é o ID do documento. Agora nós iremos criar o Inventory Changed Consumer. Aqui agora recebemos o Inventory Read Store. Criamos um Inventory Model, atualizamos aqui o Updated ID e chamamos o nosso Store Create or Update Inventory Async. E na próxima aula nós vamos então implementar essas interfaces.

---

← [Criando os Event Handlers](../m05-cqs-e-cqrs/f420-m05-a09-criando-os-event-handlers.md) · [Usando MongoDB como BD de leitura](../m05-cqs-e-cqrs/f420-m05-a11-usando-mongodb-como-bd-de-leitura.md) →
