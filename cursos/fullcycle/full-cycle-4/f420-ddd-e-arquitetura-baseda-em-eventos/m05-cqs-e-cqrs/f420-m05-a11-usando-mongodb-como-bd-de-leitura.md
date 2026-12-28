---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 11
titulo: "Usando MongoDB como BD de leitura"
duracao: "02:26"
status: transcrita
conteudo_id: 17855
video_id: "f8804740-49de-421c-bf05-b4dec69fcee5"
temas: []
---

# Usando MongoDB como BD de leitura

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Criandos os consumidores](../m05-cqs-e-cqrs/f420-m05-a10-criandos-os-consumidores.md) · [Teste Manual](../m05-cqs-e-cqrs/f420-m05-a12-teste-manual.md) →

## Transcrição

**[00:00]** Nós começaremos então implementando iReservationReadStore, e a implementação estará dentro do mesmo arquivo, já que nós vamos trabalhar somente aqui dentro dessa camada, então para simplificar eu vou criar aqui mesmo, tá? Então nós teremos aqui agora um public class ReservationReadStore, e eu vou implementar iReservationReadStore, ok? Nós não iremos entrar em detalhes aqui sobre o funcionamento do Mongo, ou sobre como trabalhar com o Mongo aqui em .NET, nós vamos simplificar essa parte aqui, foge aqui do escopo do nosso curso, tá? Então, vamos lá. Nós temos aqui a representação da nossa Collection. Então, observe que eu utilizo Database, Get Collection, Reservation Model e passo aqui o nome da nossa Collection.

**[00:46]** E aqui eu tenho a representação dela. Agora, no Create or Update Reservation, nós iremos fazer o seguinte. Nós vamos definir aqui um filtro pelo ID. Nós vamos definir aqui uma operação de upsert e nós faremos o replace one de forma assíncrona e estamos utilizando aqui o await para nós esperarmos a operação finalizar. E agora para o update reservation status, onde nós não temos todo o objeto, toda a coleção, nós vamos setar especificamente o status e a data de atualização e vamos utilizar aqui o método update one. Beleza, esse daqui então é o nosso reservationReadStore, deixa eu só converter aqui para o construtor primário, e agora nós iremos implementar o inventoryReadStore, que é mais simples, nós temos um único método aqui dentro, então vamos criar aqui a classe inventoryReadStore, implementando a inventoryReadStore, já vamos aqui usar a ideia para facilitar a nossa vida, nós faremos a mesma coisa, definiremos aqui, um campo que vai representar a nossa collection.

**[01:58]** Agora o nome dessa collection é inventory. E aqui é bem simples, é uma implementação bem parecida com a que nós fizemos para aquele método de update aqui no Reservation ReadStore. Nós precisamos aqui do async, o filtro pelo id, operação de upsert e chamamos o método de replace one. E beleza, nós já temos aqui as nossas classes de acesso ao MongoDB implementadas.

---

← [Criandos os consumidores](../m05-cqs-e-cqrs/f420-m05-a10-criandos-os-consumidores.md) · [Teste Manual](../m05-cqs-e-cqrs/f420-m05-a12-teste-manual.md) →
