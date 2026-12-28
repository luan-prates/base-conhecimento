---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Event Sourcing"
aula: 5
titulo: "Implementando o Event Store"
duracao: "07:42"
status: transcrita
conteudo_id: 17865
video_id: "a33dac30-1ed5-4b0b-acf7-ce7e5dbec878"
temas: []
---

# Implementando o Event Store

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Event Sourcing](f420-m06-event-sourcing.md)

← [Preparando o domínio para aplicar event sourcing](../m06-event-sourcing/f420-m06-a04-preparando-o-dominio-para-aplicar-event-sourcing.md) · [Criação da migração e teste manual](../m06-event-sourcing/f420-m06-a06-criacao-da-migracao-e-teste-manual.md) →

## Transcrição

**[00:00]** Pessoal, com os ajustes que nós fizemos na última aula, os eventos emitidos pela classe de reserva já possuem todas as informações que nós precisamos. Porém, nós precisamos desses mesmos ajustes em Room Type Inventory. E aqui é bem simples, basta nós estendermos de Event Sourced e podemos também remover este campo de versão, pois nós não precisaremos mais dele, já que ele vem de Event Sourced. Bom, e agora o nosso Raise Event aqui já é... chamado a partir dessa classe, onde nós incrementamos a versão e também atribuímos aggregateVersion e aggregateId. Beleza. Nós temos um problema aqui nessa classe, que é o fato de nós não termos um evento inicial, um evento de criação. Então, nós temos um método create, porém observe que ele não é chamado em nenhum lugar. Nós não temos um use case que permite a criação de uma instância desse tipo, porque antes nós considerávamos isso como sendo uma tarefa administrativa.

**[00:51]** Não queríamos adicionar essa complexidade aqui na nossa aplicação. Então, nós sempre criávamos esses registros diretamente no banco de dados. Mas aqui, agora trabalhando com Event Sourcing, nós precisamos de um evento inicial, a partir do qual nós conseguimos criar uma instância de Room Type Inventory. Porém, nós faremos isso mais para frente. Vamos deixar assim por enquanto, para que a gente já crie logo o nosso Event Store, consiga testar. E a gente já veja resultado aqui no nosso projeto. Então, agora, nós vamos trabalhar dentro do nosso projeto Shared Infrastructure, onde nós temos o Unit of Work, o DB Context, e agora nós teremos aqui um diretório que eu vou chamar de Event Store. Ele já... Ele fala aqui que eu já tenho esse diretório, que eu havia feito um teste antes. Eu vou chamar aqui de Models, tá? Somente.

**[01:42]** Então aqui nós vamos ter uma classe que vai representar justamente cada registro que vai no nosso Event Store e eu vou chamar essa classe de EventEntry, tá? Isso aqui nada mais é do que a representação de cada um dos eventos, nós não precisamos dessa classe lá no nosso domínio, já que o domínio já emite os eventos e aqui nós só extraímos algumas informações de metadata e serializamos esse evento. Então nós teremos as seguintes propriedades que eu já mostrei para vocês. Observe o id do evento, o id do agregado, a versão do agregado, o event type vai ser o nome do evento. O event data, observe que é uma string, ou seja, nós vamos só serializar e a data em que o evento foi emitido. Bom, nós vamos ter aqui um construtor para permitir a instanciação desse EventEntry.

**[02:29]** Eu tenho um construtor privado aqui sem parâmetros, porque o Entity Framework Core exige que a gente tenha esse construtor. E eu vou ter também aqui um método estático que me permite criar uma instância de EventEntry a partir de um evento, porque é sempre isso que nós vamos precisar, né? Nós temos aqui um domain event e a partir desse domain event nós criamos um EventEntry. Passando aqui o id do evento, o id do agregado, o id da versão. O event type, como eu já disse, ele é o tipo aqui. Da instância de Domain Events e nós pegamos o nome do tipo, Nós serializamos o Domain Event, Aqui é importante nós passarmos o tipo derivado de fato Da nossa instância e nós Então passamos a data de ocorrência.

**[03:16]** Beleza, então nós já temos aqui a representação de cada Uma das entradas lá no nosso Event Store. Agora nós precisamos de... Criar um mapeamento. Observe que para cada um dos agregados. Que nós temos ali no nosso domínio. Nós mapeamos para uma tabela no banco de dados. Nós teremos que fazer a mesma coisa agora. Para o nosso Event Entry. Então criarei aqui. Um Event Entry Configuration. E eu vou só copiar e colar. Porque essa parte aqui não tem muito segredo. Nós vamos só passar linha a linha aqui o que cada coisa significa, Tá? Claro, precisamos aqui de importar as nossas namespaces e beleza. Nós teremos então uma tabela EventStore. EventEntry mapeia para EventStore. A chave será EventID.

**[04:03]** Essa chave, né, EventID, ela nunca é gerada pelo banco de dados. Nós temos aqui um AggregateID. Tem aqui um nome, né, AggregateID. A mesma coisa, AggregateVersion, também não é gerado nunca, Eu acho que nós nem precisamos dessa parte aqui, E eu vou ajustar aqui porque é required, Nós precisamos obrigatoriamente informar esse campo. Nós temos o EventType com tamanho máximo de 256, EventData, nós não especificamos o tamanho máximo aqui, Temos a data de ocorrência que nós setamos sempre, Especificamos o kind da nossa data, é algo que às vezes dá... Dá algum probleminha quando nós não criamos essa conversão. E nós criamos um índice, então é muito importante.

**[04:51]** Nós temos que ter um índice aqui, o NIC, Para AggregateID e AggregateVersion para evitar qualquer problema de concorrência, Para que a gente não tenha eventos duplicados. Bom, então essa daqui é a estrutura, Esse daqui é o mapeamento do nosso agregado para a nossa tabela. Agora nós precisamos também dizer que nós vamos, De fato, utilizar essa configuração. Nós fazemos isso aqui no nosso DBContext. Então, Nós primeiro expomos esse DbSet aqui. Então, agora a partir do nosso DbContext, Nós temos acesso a EventStore, que é um DbSet de EventEntry, E nós aplicamos também a configuração a partir do nosso ModelBuilder. Beleza, então aplicamos aqui EventEntryConfiguration. Então, Agora nós já temos tudo preparado no nosso DbContext, Porém, nós precisamos trabalhar agora no nosso... Unit of Work, Porque é aqui que nós vamos criar essas instâncias E vamos armazená-las no banco de dados.

**[05:50]** Observe que nós temos alguma coisa aqui que nós não precisamos mais, Nós temos essa parte aqui de versionamento, onde nós tínhamos aquela interface IVersion, que era utilizada lá no OneType Inventory, nós acabamos de remover aquilo, então nós vamos inclusive tirar isso daqui, porque nós estávamos atualizando a versão por aqui, nós não vamos precisar mais disso, nós atualizamos de fato lá no Event Source. Nós, inclusive, podemos remover aquela interface, Tá? Acho que não tem mais nenhuma utilização, beleza? E agora, nós vamos fazer o seguinte. Observe que nós já estamos capturando todos os eventos aqui dentro, né? Nós iteramos sobre todos os agregados que emitiram algum evento e depois iteramos sobre todos esses eventos. Agora, se esse aggregate root aqui for um Event Sourced, nós precisamos, então...

**[06:41]** Salvar este evento dentro do nosso Event Store. E é isso que nós faremos. Então, observe o seguinte. If aggregateRoot is EventSourced. Então, nós adicionamos aqui um EventEntry a partir deste evento de domínio. E beleza. Basicamente, essa daqui é a alteração que nós precisávamos fazer. Dessa forma, nós já estamos capturando todos os eventos gerados pelo nosso domínio e salvando no Event Store sem ter que trabalhar na camada de Application ou mesmo na camada de Domain. De forma explícita. Dizendo que nós queremos salvar aquele. Aquele evento. É claro que nós poderíamos também. Criar aqui um. Um subscriber especial. Um event handler. Melhor dizendo. Especial. Que captura todos os domain events. E que então insere no Event Store.

**[07:30]** Mas eu achei mais fácil. Mais simples. Colocar aqui diretamente no nosso. Unit of Work. Porém, não tem nenhum problema você. Ter esse event handler. Lá na sua. Na sua camada de. de aplicação.

---

← [Preparando o domínio para aplicar event sourcing](../m06-event-sourcing/f420-m06-a04-preparando-o-dominio-para-aplicar-event-sourcing.md) · [Criação da migração e teste manual](../m06-event-sourcing/f420-m06-a06-criacao-da-migracao-e-teste-manual.md) →
