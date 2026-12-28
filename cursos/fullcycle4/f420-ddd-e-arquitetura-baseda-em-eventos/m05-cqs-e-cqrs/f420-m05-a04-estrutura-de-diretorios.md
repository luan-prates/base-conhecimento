---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 4
titulo: "Estrutura de diretórios"
duracao: "05:58"
status: transcrita
conteudo_id: 17848
video_id: "5dc1f96f-c46d-4aae-8140-d73a22c4e63a"
temas: []
---

# Estrutura de diretórios

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Handlers](../m05-cqs-e-cqrs/f420-m05-a03-handlers.md) · [Criando a query List Reservations](../m05-cqs-e-cqrs/f420-m05-a05-criando-a-query-list-reservations.md) →

## Transcrição

**[00:00]** Bom, caso você ainda não tenha entendido muito bem o que é CQRS, agora eu tenho certeza que você vai compreender, porque nós veremos na prática o que implementar CQRS significa, tá? Bom, nós iremos trabalhar aqui em dois use cases. No use case Create Reservation e Lease Reservation. Nós iremos aplicar os conceitos de CQRS nesses dois use cases. Vocês verão que para o Create Reservation nós não teremos muitas alterações. Porque nós já estamos utilizando o modelo correto para este use case. Esse use case aqui, ele é um comando e ele já trabalha com os repositórios, com os agregados, da forma como deve ser. Nós iremos simplesmente alterar aqui o diretório, alterar os nomes, para que fique mais explícito a intenção e os conceitos de CQRS aqui dentro desse use case.

**[00:52]** Agora, para o Lease Reservation nós teremos um trabalho um pouquinho maior, porque nós deveríamos trabalhar aqui com um modelo diferente, mas nós estamos trabalhando com o mesmo modelo de repositórios e agregados, ou seja, o modelo de escrita e leitura aqui, ele é o mesmo e nós precisamos segregar essa parte. Então vamos lá, nós vamos começar aqui de uma forma mais tranquila, nessa aula nós iremos somente criar alguns diretórios e apresentar a nova estrutura do nosso projeto. É claro que isso daqui é uma sugestão. Você não precisa implementar essa estrutura de diretórios, você pode implementar da forma como você preferir. A ideia aqui é que você entenda o conceito. Então vamos lá. Eu vou aqui definir agora dois diretórios. Um para comandos, para que fique explícito aqui o que é comando e o que é query, e outro queries. E agora nós teremos aqui dentro de queries uma classe, melhor dizendo, common.

**[01:48]** Onde nós vamos ter aqui primeiro o nosso Data Access Object, que será uma interface. Então nós teremos aqui Reservation DAO, Data Access Object. E bom, todos os métodos para consulta no banco de dados relacionados à reserva estarão definidos aqui nessa interface. Nós teremos também esse Reservation Output. Se você observar aqui, nós utilizamos esse Reservation Output para o Get Reservation, que é... a obtenção de uma reserva pelo ID de uma única reserva, mas nós utilizamos também para a listagem de reservas. Então, esse Lease Reservation aqui, ele também retorna Reservation Output, porém ele retorna uma lista. É por isso que nós temos dentro de uma pasta como nós vamos seguir essa mesma abordagem.

**[02:36]** Para nós não termos muito trabalho de refatoração, eu vou simplesmente alterar aqui, mover essa classe para dentro de Queries Common. Beleza? Reservation Output. E eu gostaria de alterar também para Reservation Result. Porque geralmente nós utilizamos esse sufixo aqui para os retornos dos nossos handlers. Então Reservation Result. Beleza? Deixa eu só ajustar as namespaces. Perfeito. Vamos dar um next aqui. Agora se a namespace está correta. E agora nós vamos mover o Release Reservations aqui para dentro de queries. E o nosso Create Reservation aqui para dentro de Comandos. Bom, nós precisamos alterar aqui os nomes também para fazer mais sentido, né? Aplicar as convenções corretas. Aqui em Create Reservation, nós vamos chamar, na verdade, de Render.

**[03:27]** Somente Create Reservation Render, tá? Nós já sabemos que é um comando porque está dentro da pasta Comandos. Caso você quisesse colocar Command Render, você poderia colocar também. Ao invés de Input, nós vamos colocar aqui Create Reservation Command. Beleza. Aqui em Output nós iremos colocar agora Result. E na nossa interface aqui nós teremos Create Reservation Handler. Então, beleza. Simplesmente uma refatoração aqui de nomes. Vamos deixar assim por enquanto. E nós faremos a mesma coisa aqui para Lease Reservations, tá? Então, aqui nós vamos colocar... Deixa eu começar aqui pelo handler. Beleza. Vamos alterar a interface agora. Handler também. E o nosso input aqui agora, ele na verdade será um... um query, né? Lease Reservations Query.

**[04:13]** Bom, eu acho que não deu muito certo aqui para renomear essa classe, então deixa eu ajustar ela novamente, ficou duplicado, né? Render, render. Ok, vamos alterar as namespaces novamente, refatorar aqui, ajustar as namespaces para que elas fiquem corretas de acordo com seus próprios diretórios. Acabou que nós refatoramos também alguns testes, né? As referências dos testes. Esse daqui, Create Reservation Handler, Handler, também ficou duplicado, né? Deixa eu dar uma olhada aqui. Ele acabou alterando aqui, adicionando um handler a mais depois que eu renomeei a interface. Mas eu acho que agora ficou certo, né? Então, vamos dar uma olhada aqui se os nomes das classes de testes ficaram corretos também. E beleza, aparentemente tudo certo. Nós vamos criar aqui também na camada de infraestrutura.

**[05:02]** Então, deixa eu acessar aqui. Poderíamos criar um outro projeto para o nosso Data Axis Object, mas vamos simplificar, não precisamos. Aqui o projeto é simples, então nós vamos criar um novo diretório. Eu vou chamar aqui de Daus, né? E eu vou colocar aqui a nossa classe que será Reservation Daul. Beleza? E nós precisamos, claro, implementar a Reservation Daul. E beleza, essa daqui é a estrutura básica de diretórios que nós vamos utilizar para a nossa refatoração. Novamente, nós iremos trabalhar nesses dois use cases aqui, mas eu vou deixar que vocês trabalhem por conta nos demais use cases e depois eu vou também ajustá-los aplicando esse mesmo padrão e eu subo lá no repositório para que vocês consigam acessar.

---

← [Handlers](../m05-cqs-e-cqrs/f420-m05-a03-handlers.md) · [Criando a query List Reservations](../m05-cqs-e-cqrs/f420-m05-a05-criando-a-query-list-reservations.md) →
