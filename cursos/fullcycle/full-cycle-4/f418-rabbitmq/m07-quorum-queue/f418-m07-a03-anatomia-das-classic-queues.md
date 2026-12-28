---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 3
titulo: "Anatomia das classic queues"
duracao: "12:00"
status: transcrita
conteudo_id: 16077
video_id: "e432c2b2-de0b-41b2-b895-8ff54ddd4aeb"
temas: []
---

# Anatomia das classic queues

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [O que é um RabbitMQ Cluster](../m07-quorum-queue/f418-m07-a02-o-que-e-um-rabbitmq-cluster.md) · [Anatomia das quorum queues](../m07-quorum-queue/f418-m07-a04-anatomia-das-quorum-queues.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre as Classic Queues, que são as filas que nós utilizamos até o momento. Elas podem ser mais formalmente chamadas de Classic Mirrored Queues, ou filas clássicas espelhadas. O que acontece é que em versões anteriores, o Reptime Queue não tinha espelhamento nessas filas, ou seja, ele não replicava para os nós do cluster, permitindo que nós tivéssemos mais disponibilidade, mais tolerância a falhas. Então depois foi adicionado esse mirrored, esse espelhamento. Então nós podemos chamar dessa forma, mas você vai encontrar em livros, vídeos, posts, artigos, às vezes a menção a mirrored querywi ou classic kiwi só.

**[00:49]** Eles vão acabar apontando para esse novo estilo das filas clássicas. Então, nesse estilo aqui, quando eu estiver criando a fila, seja pelo consumidor lá que tem a acerção, ou podemos chamar também de declaração da fila, da mesma forma o produtor pode fazer isso, ou podemos estar criando pelo ReptMeQ Management, é determinado um nó para essa criação. Então, nós chamamos o nó de líder. Vamos supor que eu determinei que o líder seja o nó 1. Então, dessa forma, quando o produtor e o consumidor forem se conectar para poder produzir ou consumir as mensagens, eles vão ter que fazer isso do nó líder.

**[01:53]** Ah, mas e se eu conectar em outro nó para poder fazer isso? Ele vai acabar redirecionando para o nó líder. Os outros nós são chamados de followers, que são os seguidores. Então, tudo que vai acontecendo no líder vai sendo sincronizado para os followers. Mas não significa que esse nó 1 é líder sempre. Eu posso ter uma fila 2, que está presa, ela foi criada no nó 2, então ele é o líder dessa fila e o nó 1, se eu quero que seja replicado para cá, porque não é obrigatório, a gente está rodando até o momento tudo no curso com um nó só.

**[02:46]** Aí o nó 1 seria o follower. Então, quando a gente olha para a líder e para a follower, você sempre olha com o escopo da fila em questão. Agora vamos olhar de forma mais profunda o armazenamento das mensagens, o sistema de persistência por trás dessas filas clássicas. Quando uma mensagem é publicada no Web Team Q, das mensagens, o sistema de persistência por trás dessas filas clássicas. Quando uma mensagem é publicada no Web Team Q, ela é armazenada no que a gente chama de Shared Message Store, então armazenamento compartilhado, que são arquivos que ele vai lá e escreve as mensagens de forma binária. Esses arquivos são feitos em blocos, então no bloco 1 eu posso ter x mensagens armazenadas, no outro bloco mais x mensagens. Aí as filas mantêm um índice dessas mensagens para que fique fácil.

**[03:37]** Eu sei que no índice 1 eu tenho 500 mensagens, então eu sei que eu tenho que acessar aquele bloco ali, então fica mais fácil de fazer a leitura. Também as mensagens têm o seu armazenamento pessoal, porque as mensagens têm os seus dados como nome, se ela é durável, se não é, se é exclusiva, se não é, informações como a dead letter, a exchange se estiver configurada, todos os argumentos ali ficam nesse armazenamento específico da fila e também quando vai acontecendo os acknowledgements, também vai sendo armazenado nesse storage. O ReactMQ se beneficia do próprio Erlang porque é uma linguagem que traz um ecossistema bem rico de ferramentas para poder resolver os problemas de sistemas feitos com a própria linguagem.

**[04:30]** Então, tem um banco de dados que o RAPTMQ trabalha, que é o Minesia, o Nija, que é um DB distribuído. nós temos também múltiplos nós, ele serve para poder gravar metadados das filas e informações do cluster. Ele não é usado para poder armazenar as mensagens, tá? Ele só é armazenado para essa finalidade. Por debaixo dos panos, o Nijia utiliza, e tudo isso aqui faz parte do ecossistema do Erlang, eu uso o DETS, que é o Disk Erlang Term Storage, que é como isso é armazenado no disco de fato, o Minesia acaba utilizando ele.

**[05:24]** Também tem o ets, que é tirar o Dzinho ali do dets, que é o Erlang term storage, que é um cache toda vez que o Reptmeq precisa de alguma coisa em memória, ele usa isso aqui. Então, o Erlang é uma linguagem muito eficiente. Mas, também, isso aqui não é utilizado para o Shared Message Store. O X é utilizado para situações quando ele precisa carregar as coisas para a memória, as informações das filas, as mensagens. A gente já viu um pouco do uso das coisas em memória com o RabbitMQ. um pouco do uso das coisas em memória com o RabbitMQ. As mensagens ficam em memória para que elas sejam mais rapidamente manipuladas.

**[06:13]** Elas podem estar armazenadas em disco, mas ele carrega para a memória. Ao acessar um container, nós podemos ver um pouco disso. Pegando o container do RabbitMQ, você pode fazer com o ls também, no dock, se não tiver o doc é desktop. Venho aqui em var, lib, rabbitmq, aí tem aqui o ninja, a instância em si, que ela é nomeada dessa forma, sempre coloca rabbitmq, arroba qualquer coisa se você não especificou o nome, mas dá para mudar isso aqui. E aqui nós temos vários arquivos. Em message store tem o vhost, barra que foi criado. E aqui é a parte das filas. As duas filas estão aqui, só que nomeadas de forma diferente. Então, eu tenho vários arquivos.

**[07:00]** O qi é o índice e o qs é o armazenamento. Então, pegando esse arquivo aqui, fazendo o edit, ele vai mostrar aqui plain text. Está vendo que eu tenho aqui ID 9.6. Isso aqui é uma mensagem. Ela está no formato de armazenamento. O Revit MQ faz, mas muitas informações são binárias. Esse aqui é o payload da mensagem. Então, pensando que eu tenho aqui 86 mil mensagens, eu não tenho as 86 mil mensagens aqui.

**[07:56]** Posso pegar um outro arquivo qualquer. Vou pegar esse aqui. Nós vamos ver, a mensagem já está lá para o 4734. Então, elas são armazenadas em bloco. E ver tudo isso é importante, porque agora nós vamos entender o mecanismo que é usado para a replicação. Vamos imaginar que o producer vai fazer o envio da mensagem via confirmação. Nós já vimos isso aqui no curso. Então, somente depois que a mensagem é armazenada no disco, ou seja, com o líder, nós vamos receber essa notificação. Mas isso não significa que a mensagem já foi replicada para os followers, porque isso é feito de forma assíncrona.

**[08:44]** Então, essa confirmação só garante que o líder escreveu a mensagem. Mas o que pode acontecer? Quando o líder ia iniciar a replicação para as outras filas, ele falhou. Então o RabbitMQ vai pegar esse nó e promovê-lo a líder, enquanto o outro está fora. Quando ele voltar, o nó 1 voltar, ele vai ser o follower. Mas nesse meio tempo, aquela mensagem que foi publicada, ou aquelas mensagens, pode ser mais de uma, elas estavam aqui no nó 1, o nó 2 não tinha conhecimento, novas mensagens foram publicadas no nó 2.

**[09:31]** Como fazer para poder sincronizar? Na verdade não acontece, a gente acaba perdendo essas mensagens, é de fato, é isso que acontece. Então é importante entender esse mecanismo. Então nem o Publisher Confirms garante que a mensagem não possa ser perdida caso aconteça uma falha. Mas imaginando também que essa falha não aconteça, o que o RabbitMQ tem que fazer para realizar essa sincronização para os outros followers, para os outros nós existentes. Ele tem que chegar em vários arquivos, mesmo que tenha índice, ele vai ter que às vezes mexer no índice, ele vai ter que mexer no arquivo, então envolve muito I.O., leitura e escrita.

**[10:26]** Isso pode fazer com que tanto a publicação e o consumo fiquem instáveis, não sejam eficientes como a gente está acostumado. Então, esses são problemas que se tem na fila clássica. Ela permite essa alta disponibilidade, mas a gente já viu aqui um problema. Tem problemas de performance também. Exatamente por isso que foi criado a fila Quorum para que a gente tenha um sistema mais eficiente e com mais alta disponibilidade ainda, reduzindo a perca de mensagens. Então é importante entender tudo isso, fica claro, tem o índice, ele tem que atualizar quando acontece os acknowledgements, quando acontece publicação.

**[11:16]** Às vezes a gente está lidando aqui com esse armazenamento, eu vou ter que remover uma mensagem XP, vou ter que remover essa mensagem aqui, né? Vou ter que remover essa mensagem aqui. E aí outros estão utilizando esse arquivo. Então a gente tem race conditions e outras coisas que são tratadas. e outras coisas que são tratadas. Então, tudo isso pode gerar problemas para não tornar o OptimQ tão eficiente assim. Na próxima aula, nós vamos ver como as Quorum Queues resolvem esses problemas.

---

← [O que é um RabbitMQ Cluster](../m07-quorum-queue/f418-m07-a02-o-que-e-um-rabbitmq-cluster.md) · [Anatomia das quorum queues](../m07-quorum-queue/f418-m07-a04-anatomia-das-quorum-queues.md) →
