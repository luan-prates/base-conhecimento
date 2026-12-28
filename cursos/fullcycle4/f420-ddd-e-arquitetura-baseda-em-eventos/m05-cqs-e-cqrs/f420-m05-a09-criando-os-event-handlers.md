---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 9
titulo: "Criando os Event Handlers"
duracao: "05:15"
status: transcrita
conteudo_id: 17853
video_id: "47166731-db46-4647-9407-d2b937f4516d"
temas: []
---

# Criando os Event Handlers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Emitindo os eventos de domínio](../m05-cqs-e-cqrs/f420-m05-a08-emitindo-os-eventos-de-dominio.md) · [Criandos os consumidores](../m05-cqs-e-cqrs/f420-m05-a10-criandos-os-consumidores.md) →

## Transcrição

**[00:00]** O nosso domínio já emite os eventos, porém nós ainda não capturamos esses eventos em lugar nenhum. Então nós precisamos criar agora os Event Handlers que serão responsáveis por transformar esses eventos em eventos de integração. Então primeiro nós iremos criar, definir esses eventos de integração. Começando pelo Reservation Created, então nós temos aqui esse projeto de eventos, exclusivamente para os eventos. Aqui nós precisamos somente... Adicionar as novas propriedades, os novos campos que nós adicionamos. Beleza. Nós iremos criar agora o Reservation Status Changed. Lembrando que nós definimos três eventos de integração. Então, nós temos vários eventos de domínio que mapeiam para o mesmo evento de integração. Não é um problema. Então, nós vamos aqui agora colocar esses dois campos, que são o id da reserva e o status.

**[00:51]** Precisamos importar aqui essa classe, essa namespace. E nós iremos definir o último evento, que é o InventoryChanged. Então, InventoryChanged, e aqui nós temos vários campos. Beleza. Agora nós vamos voltar aqui na nossa camada de aplicação e trabalhar nos nossos EventHandlers, começando aqui com o ajuste no ReservationCreated. Então, nós vamos aqui adicionar os campos que nós ainda precisamos adicionar. Beleza, temos aqui todos os campos, vamos só ajustar aqui, porque... Nós precisamos acessar a partir do stay period. Então, agora sim. E esse amount aqui, na verdade, primeiro nós vamos acessar o amount e o value. Agora sim. Então, nós temos a emissão do nosso evento. Para os demais event handlers, a lógica será a mesma. Então, vamos até o ReservationCancelEventHandler.

**[01:47]** E aqui basta nós publicarmos agora o evento de integração. Depois dessa lógica, aqui nós estamos fazendo a liberação dos quartos, quando a reserva é cancelada, e logo em seguida nós emitimos esse evento de integração. Agora nós precisamos também do nosso publish endpoint, lembrando que essa daqui é uma abstração que nós temos quando nós utilizamos o event bus, aqui o pacote que eu estou utilizando, e a partir dele que nós publicamos os eventos. Poderíamos também criar um outro EventRenderer para simplesmente fazer essa publicação, mas eu quis reaproveitar essa mesma classe. Nós vamos agora criar o EventRenderer para o evento de Reservation Paid, quando a reserva foi paga.

**[02:33]** E aqui nós unicamente precisamos de emitir o evento de integração. Então, importando aqui todas as namespaces necessárias, basicamente nós criamos uma instância de ReservationStatusChange, passando o id da reserva e passando o status. Observe que nós estamos transformando aqui esse enum em uma string. Quando nós utilizamos ToString passando o formato G, ele vai fazer aqui, ele vai transformar esse page aqui em string. Então, agora nós vamos criar aqui para reservation e funded, que é bem parecido. O código é basicamente o mesmo. O que muda é só o status, que agora é refunded. E agora nós precisamos trabalhar na parte de disponibilidade de quarto.

**[03:25]** Temos aqui os quatro event renders para os quatro eventos relacionados à reserva. Voltando aqui em domain só para confirmar, vamos até a pasta events e nós temos de fato esses quatro eventos aqui de reserva e dois... de relacionados à disponibilidade dos quartos. Então, precisamos de mais dois event renders aqui. O primeiro deles será o Rooms-Reserved-Event-Render. E aqui a mesma coisa. Então, observe que é até um código um pouquinho repetitivo, onde nós simplesmente mapeamos um domain event para um integration event. Não tem nada de muito complexo aqui. Aqui eu acho que nós precisamos de informações adicionais. Eu acho que não. Eu acho que eu que acabei colocando aqui o código errado. Na verdade, eu não vou precisar dessas propriedades aqui, tá?

**[04:14]** Eu acho que eu preciso somente de quantity. Eu criei esse evento aqui de forma incorreta. Então, na verdade, é o quantity que eu preciso. Deixa eu ajustar aqui. O nosso InventoryChange agora, ele possui somente esse quantity. Vamos aqui receber esse parâmetro quantity. Perfeito. E agora, voltando aqui no nosso render, nós vamos passar quantity. Provavelmente eu vou ter que ajustar aqui o outro EventRender, tá? Mas é um ajuste simples. Agora é o EventRender RoomsReleasedEventRender. Vamos pegar aqui o nosso código e vamos fazer os ajustes necessários. Então, importando as namespaces e agora nós só passamos a quantidade. Então, agora Quantity e beleza. Aparentemente nós não temos aqui nenhum erro de compilação, temos os event renders e a publicação dos eventos de integração.

---

← [Emitindo os eventos de domínio](../m05-cqs-e-cqrs/f420-m05-a08-emitindo-os-eventos-de-dominio.md) · [Criandos os consumidores](../m05-cqs-e-cqrs/f420-m05-a10-criandos-os-consumidores.md) →
