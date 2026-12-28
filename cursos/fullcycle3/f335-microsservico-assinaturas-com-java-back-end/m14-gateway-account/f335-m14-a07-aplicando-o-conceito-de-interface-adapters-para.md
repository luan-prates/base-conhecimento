---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway account"
aula: 7
titulo: "Aplicando o conceito de interface adapters para inversão de controle nos repositories"
duracao: "17:32"
status: transcrita
conteudo_id: 13248
video_id: "82ae50bf-9195-45f3-8e00-90579c13792d"
temas: []
---

# Aplicando o conceito de interface adapters para inversão de controle nos repositories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway account](f335-m14-gateway-account.md)

← [Explicando o transaction outbox pattern implementado](../m14-gateway-account/f335-m14-a06-explicando-o-transaction-outbox-pattern.md) · [TDD e implementação do método accountOfUserId](../m14-gateway-account/f335-m14-a08-tdd-e-implementacao-do-metodo-accountofuserid.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai fazer um pequeno Refact no nosso repositório pra implementar esta camadinha aqui de Interface Adapters do CleanArc nos nossos repositórios. Porque agora que a gente está usando o Spring Data Jdbc, a gente consegue fazer esta abstração em cima do nosso repositório. Porque hoje, se você for analisar o nosso repositório, ele está 100% acopladão ao Jdbc Client do Spring. Está 100% acoplado ao DB. As duas layers estão acopladas.

**[00:46]** Então, a gente quer desacoplar. E como que a gente vai fazer isso? Basicamente construindo uma camadinha de segurança, de uma interface, uma indireção, uma camada de indireção entre os componentes. Então, bora lá. Como que a gente vai começar a fazer isso? A gente vai, basicamente, criar um pacote novo aqui dentro do infrastructure. A gente pode chamar de Database, a gente pode chamar de Jdbc, Java Database Connectivity. Enfim, a gente pode chamar de qualquer forma que a gente quiser.

**[01:33]** Eu vou chamar de Jdbc. E aqui dentro, eu vou chamar de Jdbc Client e vai ser uma interface. Na verdade, eu não vou chamar de Jdbc Client, eu vou chamar de Database Client. E vai ser uma interface, que essa interface vai ser a nossa abstração. A nossa abstração de contato com o banco de dados. E aí, o que que a gente vai ter aqui? Se a gente parar pra analisar, o que que a gente usa do Jdbc Client? A gente usa, assim, sempre passando uma string de SQL, sempre passando um mapa de parâmetros e passando um RowMapper. E aí, pode retornar um Optional ou não.

**[02:25]** Então, a gente pode construir uma abstração desse sentido. Só que, na verdade, a gente não vai ter esse do Optional. Ou até podemos construir também, mas vamos começar primeiro com o do Optional. Então, a gente vai ter genérico, a gente vai retornar T, porque a gente vai fazer o One Marshall desse cara. Na verdade, vai retornar um Optional de T. E ele vai se chamar QueryOptional. E aí, a gente recebe aqui, então, uma string SQL, um mapa de string Object Params e a gente precisa receber um RowMapper, que é basicamente, se a gente for ver lá no Spring, o RowMapper, ele recebe um ResultSet e um None.

**[03:34]** O ResultSet é uma capa para pegar informação persistida, recuperada de uma consulta. Então, esse RowMapper, a gente vai precisar criar um também. Então, vamos criar aqui um RowMapping. Então, RowMapping, a gente até pode chamar RowMap, sem o mapping, para ficar mais enxuto. Não tem problema, não vai fazer diferença para a gente.

**[04:19]** E esse RowMapping, ele é basicamente, vai ter um único método que retorna T. A gente vai chamar MapRow, que recebe o ResultSet RS, e aí throws SQLException aqui. E aí, esse T, a gente recebe ele aqui, ele é tipado aqui. Então, a gente recebe esse RowMapper de T. Então, temos o nosso primeiro método, e a gente precisa de mais alguns outros métodos. Porque, para alguns casos, a gente vai ter listagem.

**[05:06]** Então, vamos colocar aqui o list, e aí a gente vai chamar de list aqui. E a gente também vai ter o update, só que o update, ele é void. Ele recebe o SQL e recebe os parâmetros, não recebe nem o RowMapper. Ah, mentira, ele não é void, ele retorna um inteiro, de quantos elementos foram alterados naquela consulta. Ah, e inclusive, a gente também pode ter uma listagem, por exemplo, sem parâmetros. A gente pode implementar aqui, não tem problema, é mais para facilitar. Uma listagem sem parâmetros aqui. E o Query, ele, na verdade, está como Query Optional, mas eu vou fazer o Query sempre retornar o...

**[05:58]** Espera aí, eu vou fazer o seguinte, eu vou mudar esse aqui para Query, esse aqui para Query, e esse aqui para Query Single. Ou então Query One, vai. Beleza. E aí, agora a gente tem que criar as nossas camadas de adaptação. Então, quem que a gente vai criar? A gente vai criar basicamente o JDBC Client Adapter. Esse JDBC Client Adapter, ele implementa o nosso Database Client.

**[06:47]** E ele recebe como parâmetro o JDBC Client aqui. Então, vamos chamar ele de Target. E aí aqui, basicamente, Objects.RequireNonLoop. Beleza. Então, já estamos avançando aqui em sentido a nossa Interface Adapter, bem desacoplado. Então, vamos lá. Query One é basicamente... Dis.target.sql.params.map.query.

**[07:44]** Ah, e aí faltou o nosso Mapper Adapter também. Então, RowMapperAdapter. Implements RowMap de T. E aqui ele tem um tipo. Então, é basicamente isso. E ele recebe um RowMapper do Spring de T Target. Então, estamos criando as layers de adaptação aqui. Objects.RequireNonLoop. E aí a gente vai chamar basicamente de Dis.target.MapRowRs.

**[08:41]** E zero aqui. Zero? Deixa eu só ver, peraí. Porque na verdade... Ah não, peraí. O RowMapper, na verdade não é o RowMapperAdapter. Eu confundi o nome. É o RowMapAdapter. Porque o RowMapper, ele é nosso. Então, a gente precisa adaptar o nosso RowMapper para funcionar com o RowMapper do Spring. E aí a gente vai ter o nosso RowMapper aqui. Ou seja, a gente está adaptando o nosso para funcionar de acordo com o do Spring.

**[09:35]** A gente nem tem esse parâmetro. Beleza, então é uma adaptação do nosso RowMapper para o RowMapper do Spring. Então, beleza. Aqui a gente vai passar o new RowMapperAdapter. Passando o mapper. E aí, Optional. Então, fizemos já o primeiro aqui. Query. Optional. Beleza. Vou copiar isso aqui, porque vai ser a mesma coisa basicamente. Aqui a diferença é que a gente não tem parâmetro. E aqui a diferença é que a gente não tem nada. Ele é um list. E como esse aqui está enxuto, vou até deixar em uma única linha. Esse aqui também está bem enxuto, né? Vou deixar em uma única linha também.

**[10:21]** Agora, esse aqui a gente tem sim parâmetro. Então, é basicamente isso. E o update. SQL.params.update. E aí a gente só vai retornar esse cara. Opa. E show de bola. Então, temos a nossa camada de adaptação. E aí é esse database client que os nossos repositórios vão depender. Então, vou colocar aqui. Vou chamar de database. Data. Database. E aí aqui a gente vai receber esse database.

**[11:07]** Database client. Database aqui. Então, a gente vai depender do database client. E não mais do low level do Spring. E aí se a gente for ver aqui, a gente não depende mais dele. E o nosso row mapping é a mesma coisa. A gente não vai depender do row map do Spring. A gente vai depender do nosso row mapper aqui. Então, é menos uma dependência do Spring. Para a camada de persistência no caso. E aí aqui basicamente a gente vai ter... Esse aqui é o optional. Então, query1. A gente tem que mudar aqui para map e passar como parâmetros. Então, query1.map.off.

**[11:55]** E o nosso mapper aqui. Como terceiro parâmetro. Até ficou mais enxuto. O next.id. Beleza. Vou até pegar esse aqui. E colocar lá para baixo. Row mapper. Bacana. Esse aqui é o update. Então, na verdade. Update. Passando parâmetros. Beleza. O ideal também é nesse nosso update. A gente ter esse catch aqui. E não precisar deixar aqui. E mapear o database integrity para outra coisa. Outra exception.

**[12:41]** Vou até já fazer isso. Daí a gente nem precisa ter esse cara aqui. Aí. Show de bola. Execute. Update. Beleza. Execute. Update. AccountOfUserId. Esse cara a gente tem que implementar ainda. Vamos implementar. E o saveAll aqui é a mesma coisa. Então, a gente vai depender do databaseClient. Database. DatabaseClient. Aqui.

**[13:26]** Database. Passando o list. Melhor, o query. Params. EventMapper. Boa. E aí, a diferença é que o nosso mapper vai retornar o RowMap. Que é a nossa implementação. Beleza. E aqui. Database.updateSql. E params. E não precisamos mais disso também aqui. Então, está bem enxuto.

**[14:12]** E aí aqui. Query. Params. RowMapper. O que ele está reclamando aqui? Deixa eu ver. Ah. É porque. Não. StringProvider. StringString. Ah, tá. Só por isso. Beleza. É isso. Então, já tiramos o acoplamento aqui. A gente não tem mais nada de Spring. Só o Annotation, que inclusive até poderia ser diferente. Poderíamos usar uma outra aqui que não depende do Spring.

**[14:59]** Mas a gente já melhorou bastante o acoplamento aqui. E aí agora a gente tem que arrumar só os nossos testes. Então, se a gente for, por exemplo, rodar os nossos testes. Eles vão quebrar porque o próprio construtor mudou. Então, vamos lá nos testes. Infrastructure. Melhor, Abstract REST Repository. E aqui, a gente basicamente precisa passar New JDBC Client Adapter aqui. E aqui também New JDBC Client Adapter aqui. E aí se a gente for dar os nossos testes agora. Todos eles vão passar.

**[15:44]** Nada vai quebrar porque vai continuar funcionando. Quebrou o lance do Kikouki. Mas não é o teste que tem a ver com o que a gente está fazendo. É porque a gente não definiu, na verdade, um Database Client. A gente precisa definir esse Bean. Então, vamos lá. Vamos fazer a definição desse Bean. Dentro de Configuration. Dentro de... A gente não tem nenhuma configuração específica para Database. Então, JDBC Config. Configuration. Proxy None. Database Client.

**[16:32]** Return New JDBC. E aqui, JDBC Client. JDBC Client. Beleza. Então, vamos mudar todos os testes de novo. Só para aquele cara que está em um teste diferente, ele para de quebrar. Já passou. Então, é isso. Espero que vocês tenham gostado. A gente até então não tinha usado essa camada de abstração de Interface Adapters. A gente acabava aqui e implementava junto. Ficava um pouco acoplado a uma interface do framework. Não era nem ao framework em si, a uma interface que ele gera. Então, estava ok também. A gente tinha que gerar aquela interface de repository, que já é uma camada de inversão de segurança.

**[17:19]** Mas como aqui a gente está usando um JDBC Client direto, a gente precisa construir essa camada de inversão que não teria por padrão. Bacana? Então, é isso. Vejo vocês na próxima aula.

---

← [Explicando o transaction outbox pattern implementado](../m14-gateway-account/f335-m14-a06-explicando-o-transaction-outbox-pattern.md) · [TDD e implementação do método accountOfUserId](../m14-gateway-account/f335-m14-a08-tdd-e-implementacao-do-metodo-accountofuserid.md) →
