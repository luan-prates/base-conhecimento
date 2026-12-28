---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka Streams"
aula: 3
titulo: "Streams vs tables"
duracao: "10:48"
status: transcrita
conteudo_id: 15519
video_id: "99816d7e-a618-4c9f-928b-43a7c6ae8c81"
temas: []
---

# Streams vs tables

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka Streams](f345-m13-kafka-streams.md)

← [Anatomia do Kafka Streams](../m13-kafka-streams/f345-m13-a02-anatomia-do-kafka-streams.md) · [Primeiro exemplo com Kafka Streams](../m13-kafka-streams/f345-m13-a04-primeiro-exemplo-com-kafka-streams.md) →

## Transcrição

**[00:00]** Salve, beleza? Continua nossa saga aqui na nossa API do catálogo. Agora nós vamos entender dois conceitos chaves que estão dentro da topologia de um Kafka Streams, que são os Streams e as Tables. E esse conhecimento vai mudar a forma também como você vê tecnologia, sua aplicação, banco de dados e etc. Então, bora aqui para a minha tela. Nós já temos definido o conceito de streams, então isso aqui de cima é justamente uma stream. A gente pode definir ela como uma sequência de mensagens ou eventos, sequência de eventos imutáveis. a gente usou o evento, sequência de eventos imutáveis, sequência, colocar, na verdade, sequenciais primeiro, sequenciais imutáveis e independentes.

**[01:00]** Uma partição ali do tópico tem cada um dos eventos sendo recebidos, pode, às vezes, ter uma relação indireta com o outro, mas eles são totalmente independentes e ordenados também, no caso, sequenciais, ordenados, ordenáveis, independentes. Você já parou para pensar que logs são streams? Porque veja só, você tem um log aí da sua aplicação, o IP 127.0.0.1, na data XPTO e tal, mais um monte de outras informações. São esses eventos sequenciais, mutáveis, ordenáveis e independentes bancos de dados também tem logs, a gente viu que o Kafka Connect conecta nos logs binários do MySQL para não sequestrar os recursos do banco e deixar para as aplicações convencionais mas o que o banco de dados vai tudo que você vai fazendo nele vai ficando armazenado.

**[02:05]** Então, eu tenho um insert into categories, um update genres, delete from videos, até mesmo um select from cast members, né? É essa sequência. E o Kafka vai capturando essa sequência. E o Kafka vai capturando essa sequência. Até mesmo quando você faz... Acrescenta um campo numa tabela, acrescenta uma tabela nova, exclui uma tabela, faz mudanças ali no esquema dos bancos de dados, ele faz essa captura também. Então, é essa sequência que vai acontecendo. Mas vamos imaginar que eu queira pegar as categorias existentes, queira contar o número de categorias.

**[02:56]** Se eu usar apenas os streams ou os logs, o que eu vou ter que fazer? Vou ter que percorrer sempre toda a lista para poder fazer o meu processamento, todo o meu cálculo necessário. Então, aí que existe o conceito de table. Table versus streams. Table, na verdade... Olha só o que eu vou falar agora. Table, na verdade, é uma representação temporal dos logs. Não é? Você está criando ali um cache para poder ficar fácil de lidar com as informações, não ter que ficar vendo todas as informações novamente.

**[03:55]** Mas se eu tiver somente os logs, eu consigo fazer qualquer coisa, né? Consigo contabilizar, ver até determinado log como que está a minha tabela de categorias. Então a gente fala que numa tabela nós temos também os eventos que vão acontecer, mas esses eventos não são imutáveis. Eles vão ser mutáveis porque ele vai causar uma transformação exatamente aqui nesse registro dessa tabela, ou aqui, ou vai ser acrescentado um novo, ou eu vou excluir algum. Então é diferente de um string. Ele é mutável, ele não é ordenável, ele não é independente, ele é dependente.

**[04:46]** Aqui pode afetar uma tabela, pode estar conectada com outra através de uma chave estrangeira, e se eu fizer alguma alteração ali, posso ser bloqueado, porque na outra tabela lá não tem o id, enfim, a gente tem um comportamento contrário de uma stream, né? E aí que é o ponto, que no Kafka nós temos tópicos e partições. E por essência, elas trabalham no formato de streams. Exatamente dessa forma aqui então já tem esse comportamento e eu posso usar esse comportamento dentro do Kafka Streams eu vou recebendo os dados e tal cada novo evento e vou fazendo alguma outra coisa e gero depois um novo evento, publico aonde eu quiser.

**[05:46]** Mas também nós conseguimos trabalhar no modo tabela. Nós temos a família das Key Tables, que são o Kafka Streams Table. Vamos pensar numa seguinte situação que eu consigo fazer com o Kafka Streams, em cima, não aqui, mas de uma tabela de... Na verdade, num cenário de vendas de produtos de um sistema de e-commerce. Então, eu quero contabilizar, sem consultar o banco de dados, o total de vendas,quele momento de cada produto. Então eu consigo gerar, através do Kafka Streams, um tópico.

**[06:34]** Total de vendas. Aí o que vai acontecer? Dentro de uma tabela, eu sou obrigado a ter uma identificação. E nós conseguimos ter uma identificação para o evento que aconteceu através da key. A gente não tem lá do Kafka Connect, ele já usa esse conceito, de ter lá um struct com id que é igual ao uuid do que aconteceu. Então já é uma forma de de identificar aquele evento ali então um que aconteceu há cinco minutos atrás que tem esse mesmo id é algo relacionado eu posso ter ali o produto que vendeu 100 isso aqui vai gerar uma mensagem dentro do tópico.

**[07:29]** Aí depois veio o produto 2 que vendeu no total 200. Agora, imaginando que o produto 1 teve uma nova venda, ele vai acabar gerando um novo evento aqui. E agora, no total, vendeu mais 200. Então, vai ser o 100 mais o 200 então o produto 1 vendeu 300 mas a questão é quando eu estou utilizando essa kick table dentro do Kafka Streams ele entende que eu estou tentando manipular o produto 1, então ele vai lá no tópico e recupera para mim, ele consegue recuperar a informação mais atualizada. Então, eu estou tendo uma sequência de eventos, mas ele sempre consegue gerenciar isso para mim.

**[08:20]** Então, ele gera um tópico novo, às vezes pode ter tópicos auxiliares por conta de joins. A gente consegue ter um comportamento similar a um de um banco de dados tradicional SQL dentro do próprio Kafka. Mas esse é o ponto. Eu tenho os eventos sendo gerados de forma sequencial, mas agora eu tenho relação entre eles. Eu tenho uma relação entre esse evento e esse aqui, diferente de um stream convencional que justamente eu tenho eventos independentes, ordenados e mutáveis. Agora aqui eu tenho uma mudança, que antes era 100 e foi para 300. Então, em determinadas situações, você trabalha com streams e com table, você precisa entender o que é necessário.

**[09:14]** Tem várias classes para que você consiga, dentro da topologia, fazer o seu devido processamento. Agora, num cenário como esse aqui, também, eu posso trabalhar com uma outra ferramenta do ecossistema do Kafka, que é o ksqlDB. Nesse cenário, inclusive o ksqlDB seria até mais simples, porque eu consigo fazer um SQL dentro do tópico, eu crio ali um novo banco de dados para poder consolidar as minhas informações. O Kafka Stream serve para cenários em que o KCQDB não serviria como esse que a gente está fazendo ali, que vai envolver fazer joins e análises dessas informações e gerar um novo evento.

**[10:07]** Vai precisar de um pouco de programação. Mas em muitos cenários eu posso às vezes usar os dois em conjuntos, enfim. A gente vê aqui como que o Kafka é uma ferramenta complexa, cheia de possibilidades e de conceitos, e uma ferramenta que vai atender a situações de grande porte. A gente não vai usar o Kafka e todo esse aparato aqui para sistemas menores. A gente vai gerenciar de outras formas. Show de bola, pessoal? Então, entendemos esse conceito aqui. Vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Anatomia do Kafka Streams](../m13-kafka-streams/f345-m13-a02-anatomia-do-kafka-streams.md) · [Primeiro exemplo com Kafka Streams](../m13-kafka-streams/f345-m13-a04-primeiro-exemplo-com-kafka-streams.md) →
