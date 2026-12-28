---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 7
titulo: "Entendendo CQRS"
duracao: "12:06"
status: transcrita
conteudo_id: 10065
video_id: "a2cc677d-a208-410e-ae9e-d9a461bfda88"
temas: []
---

# Entendendo CQRS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Event colaboration](../m01-base-conceitual/f325-m01-a06-event-colaboration.md) · [CQRS e separação física de dados](../m01-base-conceitual/f325-m01-a08-cqrs-e-separacao-fisica-de-dados.md) →

## Transcrição

**[00:00]** Bom, meu povo, agora a gente vai falar de um assunto que ele tem relação com eventos, mas ele é um assunto importante por si só. Faz parte desse mundo tanto de microserviços quanto de event-driven architecture. Isso aí sempre acaba, você sempre vai encontrar alguém falando sobre isso, a gente também vai fazer implementações disso, mas vamos falar. Nosso assunto desse momento, a gente vai falar sobre CQRS, ou CQRS, que significa Command Query Responsibility Segregation, tá?

**[01:00]** Segregation é com dois Gs? Deixa eu pegar aqui, não, não, tá certo, beleza, Command Query Responsibility Segregation e a gente também vai falar mais event sourcing. Bom, galera, o nosso foco aqui, quando a gente vai falar sobre CQRS, é importante a gente saber que existe algo chamado de CQS também. E o CQS versus o CQRS, eu não quero gastar muito tempo aqui, é que a maior diferença é o nível de granularidade, tá?

**[02:00]** Por que eu digo isso? Porque quando a gente está falando sobre CQRS, ou CQS, a gente está falando de comandos, CQS, tá? Quando a gente está enviando esses comandos, e os comandos em si, quando você pede algo, você não necessariamente precisa de um retorno, entende? Interessante? O CQS, ele também parte desse princípio, tá? Mas o que acontece nesse nosso caso, o CQS em alguns momentos, porque ele está trabalhando muito mais em nível de método, inclusive, ele precisa de retornos. O CQRS eu posso mandar um comando, uma intenção do sistema e está tudo ok, eu posso ter um void ali como um comando.

**[02:49]** A gente inclusive já vai falar sobre isso com todos os detalhes. Mas no caso do CQS, como eu estou normalmente a nível de método, a nível de código, existem alguns momentos que eu preciso de retorno ali pra gente. O exemplo muito claro é o exemplo da própria call stack, que você vai adicionando informações, mas quando você vai removendo dados da sua pilha, você remove o último dado e tem que retornar o que ficou ali pra você saber o próximo. Então isso aí acaba quebrando um pouco toda essa história e por isso que existe essa diferença, principalmente em nível de granularidade. Quando a gente está falando de CQRS, a gente está falando do sistema em si, das ações em si que a gente vai trabalhar.

**[03:40]** Agora, por que o CQRS é algo tão importante? Primeira coisa, tem um cara chamado Greg Young e ele começou a falar bastante sobre esse tipo de assunto, sobre CQRS, e o que acontece, qual é a ideia do CQRS? É você separar comando de consulta. Como assim Wesley? Vamos pensar no seguinte, vamos imaginar que eu tenho o meu sistema aqui, e esse meu sistema agora ele é dividido em duas partes.

**[04:27]** Uma parte são comandos e outras partes são consultas. Agora, eu queria entender, eu queria que você pensasse junto comigo, por que isso faz sentido em determinados casos aqui pra gente? Bom, primeira coisa que a gente tem que se ligar é que um comando, deixa eu ver se consigo aumentar essa fonte aqui, um comando, deixa assim mesmo, um comando ele é uma intenção do usuário, um comando é uma intenção de mudança do usuário.

**[05:36]** Exemplo, criar produto, legal? Ou seja, isso aqui é uma intenção pra gente, show de bola? Ou seja, criar um novo produto é uma intenção de mudança no meu sistema. Agora, o por que é tão interessante eu entender desses comandos aqui pra gente? Porque o lance é o seguinte, o comando em si, ele apenas muda algo, ele não tem o que? Retorno. Olha só que interessante, eu quero criar um produto, deixa eu falo pro meu sistema, eu quero criar um produto aí, eu não quero saber, ah, produto foi criado, ah, o produto isso, o produto, não, vamos fazer assim, cria um produto e acabou, entendeu?

**[06:29]** Essa que é a ideia quando a gente está falando de comandos. Já em consultas, a coisa fica bem interessante, tá? E o por que que é muito interessante? Porque normalmente, quando nós estamos executando comandos, nós temos o nosso modelo de domínio, nós temos as nossas regras de negócio, nós temos uma pancada de coisa, legal? Porém, quando nós precisamos consultar algo, vamos partir do princípio que a gente está trabalhando com o DDD e eu tenho o meu repositório ali, o repositório do DDD, o que o repositório faz?

**[07:19]** Ele pega os dados, consulta, sei lá, de um banco de dados e hidrata o seu modelo de domínio para que eu consiga receber os meus objetos de domínio, meus agregados, pra daí eu retornar a informação pro usuário. Agora, galera, isso aí pode ser extremamente complexo, tá? Por que que eu estou dizendo isso? Porque é complexo, eventualmente, você pegar um agregado, vou imaginar que eu tenho um pedido que tem um item do pedido, o item do pedido tem um código de autorização, o código de autorização tem um segundo código de autorização, o segundo código de autorização tem uma assinatura e essa assinatura, ela tem uma pessoa que assinou, tá?

**[08:16]** Vamos imaginar que isso é um agregado. Quando eu estou acessando e eu peço o meu pedido no meu repositório, eu tenho que hidratar os meus objetos, o meu agregado, até esse ponto e eu acredito que você já percebeu que pode dar um baita trabalho. Eu posso, eventualmente, ter que fazer um trilhão de joins, mais um outro trilhão de joins, um monte de consulta pra eu conseguir hidratar esse meu objeto de domínio, né? Esse meu agregado. Isso tem complexidade. Agora, se você separou o seu sistema numa parte onde você só tem consultas, você simplesmente tá falando, dane-se o modelo de domínio, dane-se, entre aspas, o DDD.

**[09:17]** Eu só quero esses dados e acabou. Eu só quero, por exemplo, os meus pedidos. Não quero nem o item do pedido. Então o que eu vou fazer? Eu vou fazer uma consulta, pode ser uma query, pode ter o RM, pode não ter, etc, etc, mas o grande ponto é que eu trabalhar com consultas específicas pra retornar somente os dados que a pessoa quer, é muito mais simples eu fazer dessa forma do que eu tendo que hidratar todo o meu modelo de domínio. Então você esquece do domínio da aplicação em relação a parte de consultas e apenas foca no dado.

**[10:03]** Legal? Então, olha só que interessante, eu vou colocar aqui no caso, foca apenas no dado. Legal? Foca apenas no retorno. Então aqui, no final das contas, as minhas consultas, elas são data-centric, tá? Já os meus comandos, eles não são data-centric, os meus comandos, eles têm regras de domínio, ele tem regra de negócio, o meu comando, ele tem uma pancada de coisa que vai fazer com que o meu sistema gere evento, que vai fazer com que o meu sistema armazenhe informações no banco de dados, vai fazer com que o meu sistema faça um monte de cálculos e etc.

**[10:54]** Já nas minhas queries não, eu só estou retornando informações, então eu não preciso ter esse nível de complexidade, entendeu? Os meus repositórios, vamos dizer assim, eles são mais simples. E o mais louco de tudo é que quando você está trabalhando apenas também com comandos, os repositórios do seu comando onde você vai inserir ou alterar dados também vão ser muito mais simples, porque você não vai ter, sei lá, um monte de informação que você vai ter que trazer, no máximo você vai ter que ter um find by ID ou alguma coisa assim pra você recuperar um dado pra poder fazer um update ou alguma coisa desse tipo, mas fora isso, essa parte acaba ficando muito mais simples.

**[11:40]** Então nesse ponto, quando nós estamos falando de CQRS, a gente tem que entender o porquê da parada, e não simplesmente saber o que é cada coisa. Então a gente separa escrita e alteração de leitura. Legal? No próximo vídeo a gente vai continuar falando um pouco mais sobre esse assunto. Vamos nessa!

---

← [Event colaboration](../m01-base-conceitual/f325-m01-a06-event-colaboration.md) · [CQRS e separação física de dados](../m01-base-conceitual/f325-m01-a08-cqrs-e-separacao-fisica-de-dados.md) →
