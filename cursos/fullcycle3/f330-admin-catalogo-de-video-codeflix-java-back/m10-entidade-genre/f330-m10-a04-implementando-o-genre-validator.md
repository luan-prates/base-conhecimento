---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 4
titulo: "Implementando o genre validator"
duracao: "09:20"
status: transcrita
conteudo_id: 8640
video_id: "e8fbfa78-33e3-41e1-9ae3-ac0dd5091548"
temas: []
---

# Implementando o genre validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Modelagem da entidade de genre](../m10-entidade-genre/f330-m10-a03-modelagem-da-entidade-de-genre.md) · [Testes do comportamento de ativar e desativar um genre](../m10-entidade-genre/f330-m10-a05-testes-do-comportamento-de-ativar-e-desativar-um.md) →

## Transcrição

**[00:00]** Olá, sejam todos bem-vindos para mais um vídeo. Na aula de hoje a gente vai implementar o validator de genre, o nosso validador de gênero, o gênero validator. Então, vamos lá, o que a gente precisa basicamente é algo parecido com o validator aqui de categoria. Então, normalmente eu copio e colo e modifico, mas como estamos fazendo aqui juntos, vamos fazer aqui juntos. Então, genre validator, gerei aqui o novo validator. Esse cara, lembra a estrutura que a gente fez? Ele tem que estender de validator e aí ele já vai obrigar a criar o método validate e é o construtor recebendo um validator.

**[00:48]** Então, beleza. Além desse construtor, a gente também vai receber aqui a instância do gênero que a gente vai validar. Então, vamos colocar aqui esse cara como um private final, genre aqui. Então, gis.genre igual a e-genre. Tô de bola. Aqui no validator, o que a gente vai criar? A gente vai criar parecido com o outro, que é basicamente, na verdade, para esse método aqui, a gente até pode copiar. Não vai fazer tanta diferença em nossas vidas. Vamos copiar ele aqui. Vamos passar aqui para baixo. Então, eu tô copiando o checkNameConstraints e a gente até pode copiar também esta parte aqui do min e o maxLength. A gente vai pôr aqui em cima.

**[01:42]** O min, na verdade, é 1. O min que é diferente é 1. Aqui, a gente vai chamar o genre. Então, genre.getName. Ele tá verificando se é igual a nulo, ele põe uma mensagem. Se for blank, põe uma mensagem. E, do contrário, ele põe essa outra mensagem aqui. A gente vai chamar o checkNameConstraints. Legal. Então, essa é, por ora, o validador de genre. Não tem muito segredinho. Agora, a gente tem que ir lá na sua entidade e adicionar aqui new GenreValidator passando dis, passando handler e chamar o validate. E o que a gente pode fazer aqui?

**[02:27]** Existem várias maneiras de chamar o validador. Na parte de categoria, a gente incluiu o validador. A gente não está chamando o validador na construção do objeto. A gente está chamando o validador apenas no caso de uso. Então, aqui, por exemplo, o create, o useCase, o default. A gente gera uma instância do new category e depois a gente chama o validator passando notification, por exemplo. Mas, a gente poderia fazer diferente e chamar o validator aqui no construtor também. Validate passando notification.create e aí finalVarNotification, passo notification pra cá e aí depois valida aqui, notification.hasError e aí poderíamos lançar um new NotificationException passando aqui o Notification e validando aqui. A gente pode fazer dessa maneira, então, por exemplo, teríamos que criar uma exception aqui, NotificationException, DomainException, sobrescrever no construtor. Deixa eu colapsar aqui, só que a gente não vai receber uma mensagem e nem uma lista de erros. A gente receberia,

**[04:08]** até poderia receber uma mensagem, mas o foco é receber um Notification ou um ValidationRender, que é a interface mais abstrata. Se bem que é de Notification, vamos receber um Notification. Notification. Beleza. E aqui, getErrors, então, a gente devolve todos os erros aqui para o usuário. É uma maneira de fazer isso, então, volta a mensagem aqui. Beleza, então, existe essa maneira da gente validar, assim a gente não precisa chamar o Validate depois, assim a gente já está validando no momento da construção do objeto e devolvendo um Notification. Então, é uma outra maneira de fazer, diferente da que a gente fez anteriormente, que é com either, essa maneira fica um pouco mais clean. A gente está devolvendo ainda o NotificationException, estamos trabalhando com exceptions, mas não estamos trabalhando com either e estamos trabalhando com a validação imediata e não a validação tardia, que foi como a gente trabalhou lá na parte de categoria. Então, a gente agora teria que, na verdade, modificar para encapsular a chamada do newGenera aqui para dentro, garantir que é um NotificationException e fazer isso para os outros cenários também.

**[05:52]** De novo de bola, vamos rodar esse primeiro teste aqui com o Invalid no Name, vou pôr até o Breakpoint aqui para a gente ver. Caiu no Breakpoint, ele vai cair aqui porque a gente está com Invalid no Name e o teste vai passar, porque a gente, porque está correto. Então, Fail to Validate Aggregate Generate. Legal. Então, deixa eu rodar todos os testes para ver se todos os testes estão passando. Deixa eu limpar esses outros antigos aqui, vamos rodar todos os testes.

**[06:41]** E um teste... Ah, está aqui. A mensagem está errada. Vamos corrigir a mensagem lá no nosso validator. USB 1 e 255. Rodar todos os testes de novo. E show de bola. Então, agora a gente implementou o validador, a gente implementou, recapitulando, implementamos a parte de validação aqui no nosso agregado de gênero. Diferente da validação que a gente faz com o nosso querido categoria, aqui a gente está implementando uma validação direta, uma validação imediata na construção do objeto.

**[07:29]** Então, a gente não consegue criar um objeto gênero inválido, porque no próprio construtor a gente já chama o validate também utilizando notification pattern, então a gente vai retornar todos os erros de validação de uma única vez. Só que aqui a gente está validando no construtor. Então, nos casos de uso, tanto de atualização quanto de criação do gênero, a gente não vai usar o ider mais. A gente vai usar, quer dizer, a gente até pode usar, mas aí teria que fazer um try-cat na hora de instanciar o gênero. Mas eu já não vejo tanta vantagem assim, a gente vai criá-los sem o ider quando chegar a hora, pra vocês terem o panorama das duas formas. Então, criando com uma exception e validação imediata, e o de categoria que é uma validação tardia utilizando um ider.

**[08:20]** Então, existem essas duas maneiras aí. Também é possível mudar, também ao invés de validar no construtor, também é possível validar aqui. E aí aqui retornar um ider no nosso factory method. Então, você não vai conseguir criar esse cara, porque você vai receber um ider. Então, é uma outra maneira também de trabalhar com o ider e não com exceptions, por exemplo. Existem várias abordagens, essa é uma. E aí, quem sabe num próximo agregado a gente não trabalha com essa outra abordagem, de retornar um ider direto aqui no new general, então devolve o notification, ou um general, ou conseguiu criar ou retornou com erro. E aí quem está lidando com esse erro que vai lidar de alguma outra maneira com o ider.

**[09:11]** Mas, de qualquer forma, vai funcionar do mesmo jeito. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Modelagem da entidade de genre](../m10-entidade-genre/f330-m10-a03-modelagem-da-entidade-de-genre.md) · [Testes do comportamento de ativar e desativar um genre](../m10-entidade-genre/f330-m10-a05-testes-do-comportamento-de-ativar-e-desativar-um.md) →
