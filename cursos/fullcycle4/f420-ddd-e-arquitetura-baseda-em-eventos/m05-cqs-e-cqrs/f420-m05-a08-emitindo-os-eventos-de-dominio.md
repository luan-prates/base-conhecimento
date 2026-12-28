---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 8
titulo: "Emitindo os eventos de domínio"
duracao: "04:59"
status: transcrita
conteudo_id: 17852
video_id: "3b8f6589-7395-494f-896c-c699eacc3430"
temas: []
---

# Emitindo os eventos de domínio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Segregação de banco de dados](../m05-cqs-e-cqrs/f420-m05-a07-segregacao-de-banco-de-dados.md) · [Criando os Event Handlers](../m05-cqs-e-cqrs/f420-m05-a09-criando-os-event-handlers.md) →

## Transcrição

**[00:00]** Pessoal, nesta aula nós criaremos e emitiremos os eventos que eu listei na aula anterior. Então eu coloquei aqui todos aqueles eventos e nós vamos começar aqui pelo Reservation Created Event que já existe, porém nós precisamos adicionar alguns campos. Uma vez que este evento vai se tornar um evento de integração que vai se tornar um registro no banco de dados de leitura. Portanto, tudo que nós temos aqui que define essa reserva precisa ser adicionado neste evento. Então vamos lá, vamos acessar aqui. Esta classe e eu já tenho as informações adicionais dessa classe, então eu vou só copiar aqui e colar para não perdermos tempo. Reservation ID e Amount continuam, porém nós adicionamos os novos campos. Beleza? Agora nós precisamos, claro, alterar aqui onde nós fazemos a instanciação dessa classe e perfeito.

**[00:52]** Então, primeiro evento aqui já concluído. Agora, o Reservation Cancelled. Nós precisamos adicionar um novo campo, que é o campo de status. E nós vamos precisar desse campo, porque nós vamos utilizar o mesmo evento, tanto para a reserva cancelada ou rejeitada. Por isso que eu adicionei aqui essa observação. Apesar de eu ter colocado no slide, na aula anterior, Reservation Rejected, nós não utilizaremos mais este evento. Então, vamos até o Reservation Cancelled. Observe que ele é... Tanto no cancel quanto no reject. Então agora nós precisamos somente desse status. Vamos colocar aqui o Reservation Status. E vamos adicionar também esse parâmetro ao construtor. Perfeito. Agora aqui basta nós colocarmos status.

**[01:41]** Porque ele já foi setado anteriormente. E aqui também status. Agora os demais eventos eles ainda não existem. Portanto, nós criaremos agora. Dentro da pasta Events, vamos criar aqui Reservation Page Event. Para este evento nós precisamos somente do ID da reserva, porque o próprio evento já nos diz que o status agora é Page. E a única coisa que nós precisamos atualizar no banco de leitura, utilizamos o ID para buscar o registro e atualizamos o campo de status. Então, vamos aqui voltar em Reservation para nós emitirmos este evento. Então, aqui em Mark As Paid. Nós iremos emitir este evento, porém passando somente o ID. A mesma coisa vai acontecer para o Reservation Refunded.

**[02:27]** Então, vamos criar aqui essa classe. Precisamos também somente do ID. Vou copiar e colar aqui as informações dessa classe. Vamos importar o Domain Event. Agora, aqui no Refund, nós iremos simplesmente emitir o evento. Perfeito, então. Todos os métodos que alteram o estado dessa entidade ou desse agregado, agora eles emitem eventos para nós garantirmos que o banco de dados de leitura será atualizado. Bom, nós vamos agora trabalhar aqui na nossa outra entidade, no nosso outro agregado, que é o Room Type Inventory. Nós temos aqui também o Guest Info, porém as informações do hóspede vêm... de um outro Bounded Context. Aqui vem de um outro módulo. Então, nós estamos somente duplicando informações e nós não gerenciamos, nós não alteramos o estado dos hóspedes aqui dentro deste Bounded Context.

**[03:22]** É por isso que nós não temos nada aqui, nenhum evento. Agora, aqui dentro de RoomTypeInventory, sim, nós precisamos aqui de emitir um evento para ReserveRooms e ReleaseRooms. O primeiro evento que nós precisamos criar é o RoomsReleasedInventory, RoomsReleasedEvent. Então, beleza? Eu vou copiar aqui todos os campos que nós precisamos, que é o ID do nosso RoomTypeInventory, o ID do hotel, o ID do tipo do quarto, a data e a quantidade. E nós já vamos criar aqui o RoomsReservedEvent, que é basicamente aqui a mesma coisa, tá? Os campos são os mesmos. Agora nós precisamos emitir esses eventos.

**[04:09]** Então aqui no nosso ReserveRooms nós vamos chamar aqui o RaiseEvent, NewRoomsReservedEvent, vamos verificar se o Copilot nos ajuda. Agora precisamos de algo semelhante aqui para o ReleaseRooms. E esses daqui são os únicos dois métodos que alteram o estado desse agregado. Observe que nós temos aqui o CanReserve, porém não há nenhuma alteração de estado. Nós temos aqui o Create, porém esse Create aqui, nós poderíamos criar ele de forma opcional. Depois nós pensamos se nós vamos precisar de fato desse Create. Talvez nós precisemos de um registro, de um evento também para ele, mas vamos deixar para depois. Por enquanto, nós teremos somente esses eventos.

---

← [Segregação de banco de dados](../m05-cqs-e-cqrs/f420-m05-a07-segregacao-de-banco-de-dados.md) · [Criando os Event Handlers](../m05-cqs-e-cqrs/f420-m05-a09-criando-os-event-handlers.md) →
