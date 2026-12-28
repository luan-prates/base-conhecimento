---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Repositório"
aula: 7
titulo: "Criando unit of work com Sequelize"
duracao: "16:29"
status: transcrita
conteudo_id: 11931
video_id: "26bb63cb-33b2-431e-ad0c-a6f6e4adbfa2"
temas: []
---

# Criando unit of work com Sequelize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Repositório](f344-m16-genre-repositorio.md)

← [Sobre modo transação e unit of work](../m16-genre-repositorio/f344-m16-a06-sobre-modo-transacao-e-unit-of-work.md) · [Aplicando testes no unit of work](../m16-genre-repositorio/f344-m16-a08-aplicando-testes-no-unit-of-work.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuando a saga aqui no nosso Code Freak, você de vindo do catálogo. Na última aula, nós falamos bastante sobre o modo de transação, conhecemos o padrão ali do Event Offer Work. Então, como eu expliquei para vocês, quando a gente tem uma lib que trabalha com Active Record, normalmente, a gente não vai ter Event Offer Work ali para trabalhar, que ele acaba implementando transação e acaba nos ajudando ali com aquelas situações do gênero e outras coisas, mais complexas da nossa aplicação. Então, nós temos que ter pelo menos um serviço de transação, mas a gente vai criar esse Event Offer Work, que vai implementar um dos conceitos, que é trabalhar com o modo transação, e fazendo isso, a gente acaba deixando claro ali a intenção e também depois, se eu quiser trocar a lib, mas, assim, isso, às vezes, é muito loucura para determinados projetos, outros de grande porte, de grande logividade, acaba acontecendo.

**[01:00]** Então, nós vamos criar aqui um padrão para poder trocar, se você quiser depois agregar aí um micro-RM, não vai ser complicado, mas, então, a gente vai ter esse serviço transação que vai espelhar as ideias do Event Offer Work. Então, bora aqui para o VS Code. A primeira coisa que a gente vai fazer aqui no módulo shared, que vai ser reusado aqui pelos outros, na parte de repositório, porque ele tem a ver muito com os repositórios, eu vou criar um Unit Offer Work .interface.ts. Então, a gente vai ter aqui uma interface, que até o Copilot já sugeriu ali o próprio nome. Então, aqui, a gente vai criar algumas coisas necessárias a princípio e depois a gente vai agregar outras coisas lá no vídeo.

**[01:53]** E a gente vai ter outras necessidades. Então, de qualquer forma, como aqui eu vou trabalhar com o modo transação, o Unit Offer Work nativo não precisaria de um start, eu preciso de um start para poder iniciar a minha transação, o commit para poder finalizar a transação ali e persistir todo mundo, e o rollback para desfazer tudo o que foi feito. Então, tudo isso aqui é promise void, não tem que retornar nada. Aí eu quero colocar aqui também um outro método, que isso aqui vai ser importante para os repositórios, que vai ser um getTransaction, que vai retornar um N, que quem estiver implementando isso aqui que vai definir, que vai ser a instância ali do transaction, que normalmente o RN tem, e no caso desse colize a gente vai acabar precisando para poder toda a transação que acontecer, a gente vai colocando a instância do transaction.

**[02:53]** Além disso, o último método que eu quero colocar aqui é um do, que vamos imaginar o seguinte, agora que eu estiver trabalhando com esse Unit Offer Work nos use cases, que é o use case que vai definir onde começa e onde termina, então a gente vai fazer lá o start, aí depois faz o commit, e aí tem que ficar colocando um try catch, se acontecer uma zika qualquer, aí faz o rollback. A gente vai ficar fazendo isso aqui sempre, e vai ser sempre assim, então o do vai ser justamente para poder abstrair isso. Eu vou passar aqui uma work function, que vai acabar recebendo, ela vai ser uma função, vai ser uma função, então ela vai receber aqui a instância, que eu vou chamar o o, toda vez que eu colocar o o é o acrônimo do Unit Offer Work para poder ficar mais fácil.

**[03:54]** Então, eu recebo aqui a instância do próprio Unit Offer Work apenas para poder ficar mais fácil, e aí eu posso devolver alguma coisa, aqui uma promessa, porque vai executar com promessa mesmo, então isso aqui vai ser sempre uma promessa que acaba retornando uma promessa desse próprio T. Então, esse T pode ser um generic que a gente define aqui, que aí tem um... o que eu acabar retornando na hora que eu colocar essa função, vamos supor que eu retorno um inteiro, ele acaba colocando inteiro aqui automaticamente, a gente acaba usando essa estratégia da inferência do generic, que é algo bem bacana do generic do TypeScript, que vem aí do Java, do C Sharp.

**[04:43]** Então, nós temos isso aqui, agora, na parte de infra de database, no SQLite, eu vou acabar criando o Unit Offer Work para o SQLite. Então, vai ser uma classe com o mesmo nome, Unit Offer Work. SQLite implementa a interface. Aí aqui, vou pedir para ele implementar todos os métodos, beleza, tem todos os métodos ali implementados. Aí, aqui no caso do SQLite, a primeira coisa que eu preciso fazer é que no construtor eu vou receber a instância do SQLite, claro.

**[05:36]** Então, aqui eu não preciso nem colocar o SQLite do TypeScript, eu vou colocar o SQLite do próprio SQLite, que o SQLite do TypeScript é a herda dele, então, eu vou colocar o mais genérico. Então, quando eu iniciar aqui uma transação, esse é o primeiro passo, eu vou precisar guardar a instância daquele transaction, que inclusive a gente conversou na aula passada. Então, eu vou criar aqui uma variável priva desse transaction, cuidado, porque tem vários aqui, tem que ser o do SQLite ali. Então, quando eu iniciar, eu passo um distransaction é igual ao SQLite transaction, que inclusive isso aqui é async e aqui é o await.

**[06:25]** Mas vamos supor que eu chame esse start ali, eu estou dentro do use case, eu chamo ele várias vezes, eu não quero iniciar uma nova transação, que acaba bagunçando tudo. Então, eu faço um if que se eu não tiver o transaction, aí eu inicio, caso contrário. Então, beleza. Para o caso do commit, vai ser simples, a gente simplesmente faz o commit aqui e faz o commit. E faz o await e aqui é async. Beleza. Aqui para o holdback, faz um distransaction holdback. E aí coloca await aqui e holdback.

**[07:16]** Se eu quiser pegar a minha transação, só faço um return. Então, veja que ele não está sendo difícil, mas aqui a gente está criando mais uma variação, mas aqui a gente está criando mais um serviço de transação, mas depois, na hora que a gente for trabalhar com os eventos de domínio, aí ele vai se comportar um pouquinho mais como um unit of work. Uma coisa que eu tenho que tomar cuidado aqui, que na hora que eu vou fazer o commit e o holdback, eu tenho que ter transaction. E aí eu quero lançar um erro aqui nos dois casos, se eu não tiver. Então, vamos criar aqui embaixo um private validate transaction.

**[08:03]** Então, eu olho. Se eu não tiver transaction, aí eu posso lançar um erro aqui. Eu não vou criar um erro personalizado no momento, mas a gente coloca um no transaction started. Já está mais que suficiente. Então, a gente vai fazer aqui um validate transaction e validate transaction antes de fazer. Aí depois, se eu executar o commit, eu posso querer, às vezes, trabalhar com a transação de novo, então eu anulo ela aqui e anulo ela aqui. Então, a gente vai colocar aqui em cima, como tem aquele struct no lado, por isso que é bom trabalhar com o TypeScript, com os structs.

**[08:54]** Agora sim, eu vou ser exigido de colocar um null aqui. Então, ele vai falar, opa, pode ser possivelmente null, mas como a gente já validou a transação, aqui eu garanto com assertion null e aqui eu garanto também com assertion null. Beleza. Agora, no caso aqui do nosso do, o que a gente vai acabar fazendo? Um try-catch. Então, já vamos colocar aqui esse try-catch. Primeira coisa, eu vou olhar se eu tiver a transação. Se eu já tiver a transação, às vezes eu estou fazendo o do e eu fiz o start antes, então eu já tenho aqui a instância da transação.

**[09:41]** Então, eu vou chamar o meu workfn, passando eu mesmo como referência, porque a gente não recebe o próprio unit of work, então, eu passo o await para poder esperar isso acontecer, isso vai ter um resultado que é quem está usando o que define e aí a gente devolve esse resultado e coloca um null no transaction. E a gente continua utilizando. Então, aqui, beleza. Depois a gente vê essa questão do erro. Agora, se eu não tiver a transação, então a gente pode usar aqui o próprio fn e também do transaction do SQLizer. Então, eu já faço assim, this SQLizer transaction, ele aceita passar uma função, que é que eu recebo o transaction, que eu vou chamar de T, a instância dele, e aí nós colocamos, por enquanto, aqui o T igual a transaction, porque é esse transaction que os repositórios vão acabar utilizando.

**[10:51]** Aí eu executo a minha função, executei aqui a função, coloquei o null. Eu tenho que retornar esse cara. Dá para a gente poder retornar, inclusive aqui eu estou esquecendo de fazer uma coisa. O erro daqui era que está faltando o await. Aí, eu já posso matar aqui o meu transaction, faço return, então o que eu retornar aqui vai ser o que vai retornar aqui, e pronto. Aí, se caso der alguma zica nisso que eu estou fazendo, a gente só mata a transação.

**[11:42]** Quando eu estou falando em matar na transação, não estou matando no banco de dados, eu estou anulando ela, colocando um null nela. Porque assim, se eu tiver um UnitOfWorks colize, aí eu vou fazer um do. Aí eu tenho essa arrow function para poder lidar aqui, aí eu posso fazer alguma coisa com o ou, mas se eu já estou aqui dentro, o que normalmente a gente vai fazer é o bis, repo, um, insert, não vai mudar a forma da gente trabalhar, eu posso fazer insert e outras coisas também. Então, ou ele vai executar aqui com essa transação, ou vai executar aqui, se eu não tiver.

**[12:39]** Aqui, se eu tiver a transação e eu vou ter iniciado ela com start, porque caiu nesse if que eu vou acabar executando aqui, então, seria interessante que eu fizesse um rollback nela antes. E aí, eu vou usar o optional chain, porque às vezes eu já não tenho ela para evitar qualquer problema, mas aí eu coloco ela como null aqui. Agora, aqui eu não tenho que me preocupar, porque se ele der algum erro aqui, ele já está fazendo o rollback.

**[13:29]** Inclusive, tem como fazer uma verificação. Com transaction, não tem como fazer uma verificação aqui, porque se ele der um erro, a gente está colocando ele aqui, se der um erro aqui, eu vou ter o transaction, eu vou tentar fazer o rollback. Então, aqui eu vou fazer um... Se eu tentar fazer o rollback, esse rollback aqui seria o manual, eu tenho que só tomar o devido cuidado.

**[14:16]** Aqui eu vou colocar esse cara no outro método, try, rollback. E aí, a gente acaba fazendo isso aqui com o try. Posso colocar um console error aqui, só para saber o que aconteceu. Aqui eu tento fazer esse rollback. Porque se acontecer um erro aqui, ou eu poderia saber se ele veio aqui dentro, também acho que é possível fazer esse rollback. Então, eu vou tentar fazer esse rollback. Para saber se ele veio aqui dentro, também acho que seria melhor.

**[15:11]** If auto transaction igual a false. Então, se ele entrar aqui, a gente vai colocá-lo como true. Tem que ser com let. E eu terei que ir lá para cima. Então, eu coloco como true. E aí, eu verifico se não é auto, que eu vou fazer o rollback. Pronto.

**[16:00]** Eu sei que se ele não entrou aqui, o que eu tenho que fazer. E mesmo assim, se eu não tiver o transaction aqui, eu não corro o risco também de dar erro, porque ele vai fazer a verificação. Ele só vai executar o rollback se a variável existir. Então, pronto. Já está aqui, zero bala, o nosso Unit of Work. A gente vai fazer o teste na próxima aula, só para a gente poder validar esse funcionamento. Então, pessoal, vamos seguir nossa saga. É isso aí. Até a próxima.

---

← [Sobre modo transação e unit of work](../m16-genre-repositorio/f344-m16-a06-sobre-modo-transacao-e-unit-of-work.md) · [Aplicando testes no unit of work](../m16-genre-repositorio/f344-m16-a08-aplicando-testes-no-unit-of-work.md) →
