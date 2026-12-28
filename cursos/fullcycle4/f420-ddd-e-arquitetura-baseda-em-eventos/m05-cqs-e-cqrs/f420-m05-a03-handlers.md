---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 3
titulo: "Handlers"
duracao: "04:40"
status: transcrita
conteudo_id: 17847
video_id: "69a08cab-00c6-47f1-bf89-a945bd7b1227"
temas: []
---

# Handlers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Por que adotar CQRS](../m05-cqs-e-cqrs/f420-m05-a02-por-que-adotar-cqrs.md) · [Estrutura de diretórios](../m05-cqs-e-cqrs/f420-m05-a04-estrutura-de-diretorios.md) →

## Transcrição

**[00:00]** Com a adoção de CQRS nas nossas aplicações, agora nós teremos uma categoria nova de componentes que são os handlers, que na verdade não é uma categoria nova, tá? Na verdade é simplesmente um nome diferente. Agora nossos use cases ou application services, seja lá o que for que você esteja utilizando, passam a ser chamados de command handlers ou query handlers, tá? Bom, pode parecer simplesmente uma mudança de nomes. E às vezes vai ser de fato uma mudança de nomes, porém é algo importante, porque nós vamos estar adotando as convenções que a comunidade também adota. Então qualquer um que bater o olho ali na sua aplicação, ao ver Command Handlers e Query Handlers, eles vão entender que você está utilizando o CQRS e também deixa explícito ali a intenção, né? A intenção que você tem com a criação daquela classe, com a criação daquele Command Handler ou Query Handler. E detalhe, Esses query handlers aqui, às vezes, eles não vão existir, tá?

**[01:01]** Pode acontecer de você querer simplificar ali os seus query handlers para que a sua camada de apresentação, o seu controller, por exemplo, simplesmente acesse um Data Access Object, um DAO, que já vai retornar as suas informações sem mesmo passar pela camada de aplicação. Pode ser isso, você pode fazer isso aí. Sem nenhum problema, tá? É claro que você não vai acessar diretamente aquele objeto, né? Definido na infraestrutura, não. Você vai ter uma interface ali, definida pela própria camada de apresentação, que é implementada na camada de infraestrutura, mas sem passar pela camada de aplicação. Então, vai depender daquilo que você preferir, tá? Porém, é bem comum nós ouvirmos aí falar de Command Handlers e Query Handlers, tá? Novamente, não é o nome...

**[01:50]** Não é porque você alterou o nome dos seus use cases que agora você adota CQRS. É importante que a intenção proposta por esse padrão esteja implementada no seu código. Não faz sentido você ter ali um query render, por exemplo, que altera o estado da sua aplicação. Isso aí não é adotar CQRS, beleza? Bom, existem três estilos diferentes mais comuns de nós implementarmos os renders, de nós organizarmos esses renders. O primeiro deles é de forma categorizada, ou seja, um Application Service com vários handlers. Então, se a sua aplicação utiliza Application Services com vários métodos, às vezes você tem ali um Application Service de Customer, e aí você tem um Get Customer, um Create Customer e vários outros métodos dessa forma.

**[02:39]** Às vezes você pode simplesmente segregar o que é leitura, o que é escrita, mas ainda manter uma classe com... vários métodos. Então, você pode fazer isso sem nenhum problema. Uma Application Service com vários handlers. Existem também aqueles que são dedicados, onde cada handler em uma classe possui somente um único método. Então, na verdade, nós temos uma classe com um único handler, com um único método. Se você tem a sua aplicação já utilizando Clean Architecture e você está pensando em adotar CQRS, Provavelmente você vai adotar aqui esse estilo, onde você vai ter handlers dedicados. É muito mais simples. Na verdade, provavelmente o seu use case já está bem preparado para adotar esse CQRS dessa forma aqui.

**[03:27]** E é a forma que eu prefiro. Agora, existe também aqui um estilo, que é o estilo de messaging, e ele é aplicado exclusivamente aos comandos. Quando nós queremos que esses comandos sejam processados, sejam manipulados de forma assíncrona, utilizando runners dedicados. Então, ao invés de você processar o seu comando de forma assíncrona, você faz simplesmente uma validação inicial, verifica se o input do usuário está correto, não tem nenhum problema de formatação. E ao invés de chamar o handler, você emite uma mensagem. Você vai, por exemplo, emitir uma mensagem para o RabbitMQ para que o handler, então, processe essa mensagem de forma assíncrona, tá?

**[04:14]** É claro, essa abordagem aqui é bem interessante, porém ela é muito mais complexa. Então, se você está começando agora, eu sugiro que você comece com uma das abordagens síncronas. Beleza? Então, um handler nada mais é do que um manipulador do seu comando ou então... da sua query, aquilo que antes você chamava simplesmente de application service ou de use case, agora nós dividimos em command handler ou query handler.

---

← [Por que adotar CQRS](../m05-cqs-e-cqrs/f420-m05-a02-por-que-adotar-cqrs.md) · [Estrutura de diretórios](../m05-cqs-e-cqrs/f420-m05-a04-estrutura-de-diretorios.md) →
