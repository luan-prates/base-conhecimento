---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Introdução"
aula: 6
titulo: "Modelo do Domínio"
duracao: "05:14"
status: transcrita
conteudo_id: 16790
video_id: "53bd499a-a567-4714-bced-a7d266eec89e"
temas: []
---

# Modelo do Domínio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Introdução](f422-m01-introducao.md)

← [Apresentando o projeto prático](../m01-introducao/f422-m01-a05-apresentando-o-projeto-pratico.md) · [Sobre a apresentação do código-fonte](../m02-apresentacao-do-modulo/f422-m02-a01-sobre-a-apresentacao-do-codigo-fonte.md) →

## Transcrição

**[00:00]** Bom, pessoal, eu trouxe aqui para vocês agora o diagrama de classes do modelo do nosso domínio, e eu estou considerando aqui somente os nossos agregados. Nós teremos um modelo simples, todos os nossos agregados serão simples, compostos por uma única entidade, que será a própria raiz da agregação. Não teremos ali outras entidades dentro de um mesmo agregado, porém teremos alguns value objects. Por isso que eu falei também para vocês que era importante relembrar os conceitos de DDD, porque nós utilizaremos bastante TDD aqui no nosso projeto. Então, vamos lá. Vamos dar aqui uma passada por essas classes, por essas entidades. Começando aqui por Hotel, que é um agregado simples. Nós temos somente o ID, o nome e o endereço. Observe que o tipo de endereço é Address, que é um Value Object. Eu não coloquei os Value Objects aqui no diagrama para simplificar.

**[00:52]** Nós temos aqui também o tipo do quarto, que possui somente o ID e a descrição. Entenda o tipo do quarto como sendo, por exemplo, uma suite master, um quarto triplo ou um quarto com vista pro mar, algo do tipo, tá? Nós temos aqui também a classe que representa um quarto, onde nós temos o ID, o ID do hotel, o tipo do quarto, em qual andar que aquele quarto está, qual que é o número e se o quarto está disponível ou não. Essa plaga aqui é bem importante, porque às vezes aquele quarto está em manutenção, portanto, ele não deve ser considerado quando nós estivermos trabalhando com o controle de disponibilidade de quartos. Nós temos aqui também uma outra classe que representa o valor de uma hospedagem em um determinado dia para um determinado tipo de quarto em um determinado hotel. Observe que nós temos aqui o ID, o ID do hotel, o tipo do quarto, a data e o rate, que seria o valor, a taxa, que é do tipo money, que é outro velho object que nós teremos. Nós temos aqui agora a parte de reservas, então vamos dar uma olhada aqui na classe reservation, onde nós temos o ID da reserva, o ID do hotel, o tipo do quarto que nós estamos reservando, o período de estadia, que é um date range, ou seja, Temos a data inicial e a data final, nós temos o status, temos o ID do nosso hóspede, a quantidade de quartos que nós reservamos nessa reserva específica, nós temos aqui o valor total da reserva e temos também a data de criação.

**[02:30]** Observe que é um modelo simplificado, porque nós temos aqui que uma reserva será para um tipo único de tipo de quarto, mas às vezes numa reserva você pode reservar quartos de diferentes tipos, mas aqui nós estamos simplificando. Bom, aqui nós temos um status, e esse status é representado por esse enum aqui, reservation status, que possui os seguintes valores, pending, que será o status da reserva no momento em que nós criarmos a reserva, pago que será depois que a reserva for paga, cancelado caso o cliente ele decida cancelar, o hóspede, melhor dizendo, decida cancelar aquela reserva, rejeitado que é quando o pagamento ele falhou e reembolsado que é quando houve um pedido de cancelamento da reserva com possibilidade de reembolso. Nós temos também a classe Payment, que representa o pagamento, que possui um ID, o ID da reserva com a qual esse pagamento está associado, o valor do pagamento, o status do pagamento, a data de processamento desse pagamento, e o ID da transação. Observe que status aqui é um enum do tipo payment status, onde os valores possíveis são pendente. No momento que o pagamento é criado, ele é registrado, nós associamos aqui o status de pending. Lembrando, nas nossas regras de negócio, nós falamos que quando uma reserva é criada, um registro de pagamento também deve ser criado com status de pending.

**[04:00]** Depois, no momento em que esse pagamento está sendo processado, nós alteramos aqui para Processing. Quando finalizou, nós vamos atualizar para Completed ou Failed. E caso haja um reembolso, nós vamos atualizar aqui para Refunded. Bom, pessoal, para que a gente consiga concluir uma reserva, é preciso que existam quartos disponíveis. É por isso que nós temos a classe RoomType Inventory. Basicamente, seria ali o nosso controle de disponibilidade por tipo de quarto, onde nós teremos o ID, o ID do hotel, o tipo de quarto, a data, o total de quartos para aquela data específica, daquele tipo e para aquele hotel, o total de quartos reservados naquele dia, também para aquele tipo específico e naquele hotel, e a quantidade de quartos, então, disponíveis. Portanto, no momento de nós criarmos a reserva, nós precisamos consultar este campo, Available Inventory, para esse Room Type ID, para esse hotel específico e nas datas que o usuário escolheu aqui em Stay Period. Beleza? Para finalizar, nós temos a classe Guest, que representa um hóspede. Essa classe possui o ID, o primeiro nome, o último nome, o e-mail e o nome completo.

---

← [Apresentando o projeto prático](../m01-introducao/f422-m01-a05-apresentando-o-projeto-pratico.md) · [Sobre a apresentação do código-fonte](../m02-apresentacao-do-modulo/f422-m02-a01-sobre-a-apresentacao-do-codigo-fonte.md) →
