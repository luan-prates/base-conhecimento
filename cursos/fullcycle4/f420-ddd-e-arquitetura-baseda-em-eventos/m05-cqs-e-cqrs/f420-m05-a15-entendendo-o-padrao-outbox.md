---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 15
titulo: "Entendendo o padrão Outbox"
duracao: "07:42"
status: transcrita
conteudo_id: 17859
video_id: "18b79fc7-280c-4945-897c-88005eb652b1"
temas: []
---

# Entendendo o padrão Outbox

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Enriquecimento de eventos](../m05-cqs-e-cqrs/f420-m05-a14-enriquecimento-de-eventos.md) · [Implementando o padrão Outbox](../m05-cqs-e-cqrs/f420-m05-a16-implementando-o-padrao-outbox.md) →

## Transcrição

**[00:00]** Nas últimas aulas nós fizemos alguns testes manuais, porém nós não executamos os testes de integração que temos aqui no projeto. Ao executar esses testes, eu verifiquei que um deles está falhando. E esse caso de teste aqui, ele é bem específico e ele revela um problema que nós temos aqui na nossa aplicação, que pode ser comum em muitas aplicações e muita gente às vezes não dá a devida importância, tá? Então nós vamos entender o que está acontecendo aqui. Primeiro eu preciso falar aqui que eu... excluir duas classes de testes, que são as nossas duas queries, GetReservation e LeaseReservations, porque agora nós precisamos configurar o Mongo, precisamos ajustar esses testes, então eu vou deixar essa parte aí como uma tarefa de casa para vocês. Bom, esse caso de teste, ele valida se a reserva foi criada com sucesso, valida também se houve aqui atualização da disponibilidade dos quartos, E valida a criação de um registro de pagamento pendente.

**[01:00]** Esse pagamento, ele é criado em um outro Bounded Context. Ele faz parte de outro Bounded Context, que é o Bounded Context de pagamentos. Então, observe que nós temos aqui um consumidor de eventos dentro de Payments que ouve os eventos de reserva criada, Reservation Created. Então, quando isso acontece, quando uma reserva é criada, esse evento é consumido aqui por Payments, onde um... Pending payment, um pagamento pendente, é criado com o ID da reserva, o valor e a moeda. Então é basicamente isso o que acontece. Porém, o que eu acho interessante é que se eu, por exemplo, executar aqui o teste de forma individual, esse teste será executado com sucesso. Nós não teremos nenhum problema. Por algum motivo, quando eu executo vários testes ao mesmo tempo, aí nós temos esse problema.

**[01:50]** Quando eu fui fazer o debug, verificar o que poderia estar acontecendo, Eu verifiquei o seguinte, vamos entender aqui primeiro, voltar aqui no nosso Unit of Work, nós já passamos por essa classe algumas vezes, então você já deve estar familiarizado. Nós primeiro publicamos os eventos, então ao fazermos o commit, antes de de fato nós comitarmos a transação, nós verificamos quais eventos foram emitidos, nós então publicamos esses eventos, removemos aqui os eventos, e somente depois disso nós... Fazemos aqui o Save Changes e damos o commit na transação. Inclusive, nós atualizamos aqui também um campo de versão. Então, a publicação do evento acontece antes de a transação ser comitada de fato.

**[02:38]** E o que acontece algumas vezes é que este evento, o evento aqui de Reservation Created, ele é consumido antes de a transação ser publicada ou antes da transação ser comitada. Então quando chega aqui, a transação ainda não foi comitada, portanto eu não tenho aquela reserva salva no meu banco de dados, eu não tenho esse reservation ID. E como nós estamos no monolito modular, nós estamos utilizando o mesmo banco de dados. Então quando eu chego aqui e tento criar o meu pagamento pendente apontando para esse reservation ID que não existe, eu vou ter um erro. Então esse é o problema que está acontecendo, tanto é que se eu colocar aqui um pequeno... eu vou colocar aqui um delay de 20 segundos, por exemplo.

**[03:25]** Vai ser o suficiente para dar tempo de a minha transação ser comitada, e aí sim o meu teste não vai falhar mais. Então, observe aqui que a execução individual do teste funcionou sem nenhum problema. Agora eu vou colocar o teste de novo para ser executado em paralelo, ou junto com outros testes aqui, para vocês verificarem que com esse delay, agora, mesmo dessa forma aqui, o teste será executado sem nenhum problema, tá? Então, perfeito. Não tivemos agora problema na execução. Então, o que acontece, então, é isso, né? É o evento sendo capturado aqui dentro antes mesmo de a transação ser comitada. E se você estiver atento, você vai perceber que isso é um problema. Porque, e o que aconteceria se desse algum problema aqui no meu Save Changes, no meu commit? Se a minha aplicação caísse antes de comitar.

**[04:17]** Então, pensa na inconsistência que eu teria. Eu teria emitido o evento para algo que, na verdade, não existe, para algo que, na verdade, deu erro. Então, o ideal de acontecer aqui é nós termos atomicidade. Ou nós comitamos e enviamos o evento com sucesso, ou nada disso acontece. Você poderia pensar, bom, então, ao invés de nós publicarmos aqui os eventos antes de comitar, nós simplesmente salvamos aqui os eventos publicados, os eventos emitidos pelo domínio, mas não publicamos. Nós deixamos para publicar somente aqui depois do commit async. É uma opção, porém não resolve de forma nenhuma o nosso problema, porque nós podemos comitar, mas no momento de publicar o broker pode estar fora do ar, ou então a aplicação cai. E aí nós teremos lá os eventos, nós teremos aquela transação comitada, porém sem a emissão de eventos.

**[05:14]** Então, para nós resolvermos esse problema, nós precisamos aqui aplicar um determinado padrão que vai nos ajudar a resolver isso de uma forma relativamente simples, já que nós estamos trabalhando com um banco de dados aqui com suporte a transações ACID, que é o padrão Outbox. Então eu tenho aqui um diagrama que vai nos mostrar como esse padrão Outbox funciona. Nós temos o seguinte, nós... Ao comitar qualquer transação, nós vamos salvar aqui a reserva, por exemplo, estamos falando do contexto de criação de reserva, porém, nós não vamos imediatamente publicar esses eventos, o evento de reservation created, por exemplo, e de inventory changed. Não, nós vamos salvar as informações do evento, o nome do evento, o payload do evento e o status para esse evento.

**[06:03]** no mesmo banco de dados. Então, nós vamos ter aqui uma tabela no nosso banco de dados, lá no Postgres mesmo, junto lá com a tabela de reservas, De guests e todas as outras tabelas. Nós teremos uma outra que será Outbox ou Eventos, seja lá qual for o nome que você preferir, onde nós teremos o payload desses eventos, todos os eventos emitidos. E nós vamos salvar esses eventos com status de pendente. E tudo isso na mesma transação. Então, ou... Todas essas informações são salvas no banco de dados, a reserva junto com os eventos ou nada é salvo. Isso daqui está no contexto de atomicidade. Depois disso, nós teremos aqui um message consumer, que é um processo que ele vai ficar consultando essa tabela de outbox, verificando quais são os eventos pendentes e ele vai então publicar esses eventos pendentes para o nosso message broker.

**[06:55]** Quando ele fizer a publicação, ele atualiza o status aqui para... Enviado, por exemplo. Dessa forma, nós temos a garantia de que quando eu comitar a minha transação, eu não perderia os meus eventos, porque os meus eventos fazem parte da transação. Se a minha aplicação cair depois de a transação ser comitada, e eu ainda não tiver emitido essas mensagens para o broker, não tem problema. Por quê? Quando a minha aplicação subir de novo, o meu message consumer vai subir também, vai verificar que ele ainda tem eventos pendentes para serem publicados e fará então a publicação desses eventos. Então, a ideia do Outbox Pattern é essa. Eu espero que você tenha entendido. Na próxima aula, nós vamos implementar.

---

← [Enriquecimento de eventos](../m05-cqs-e-cqrs/f420-m05-a14-enriquecimento-de-eventos.md) · [Implementando o padrão Outbox](../m05-cqs-e-cqrs/f420-m05-a16-implementando-o-padrao-outbox.md) →
