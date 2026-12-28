---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Primeiros contatos com RabbitMQ"
aula: 7
titulo: "Primeiro exemplo de producer e consumer"
duracao: "08:02"
status: transcrita
conteudo_id: 15883
video_id: "8ff7a63b-1afd-4e74-8422-2f3ba2060570"
temas: []
---

# Primeiro exemplo de producer e consumer

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Primeiros contatos com RabbitMQ](f418-m03-primeiros-contatos-com-rabbitmq.md)

← [Primeiro exemplo de conexão com RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a06-primeiro-exemplo-de-conexao-com-rabbitmq.md) · [Formato das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a01-formato-das-mensagens.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver pela primeira vez um exemplo de produção de mensagem e consumo no Revitme, que é através de um consumidor. Nós vamos utilizar este exemplo da pasta 02.consumer.producer, que tem esses dois arquivos, producer.ts e consumer.ts. O arquivo de producer é semelhante ao que foi visto na aula anterior com a conexão, mas ele vai fazer a produção da mensagem. Então estabelece-se essa função producer que trabalha com a promessa do JavaScript e aqui embaixo está se chamando ela, se caso acontecer algum erro, é revertido por esse console erro mostrado na tela. Logo no início, estabelece-se a conexão com o ReptMQ e cria-se o canal.

**[00:46]** Nós temos sempre que lembrar que tudo que vai ser feito no ReptMQ é feito através do canal. Aí aqui embaixo é a lógica para fazer a publicação. Então tem duas variáveis, uma para poder armazenar o valor com o nome da fila que será publicada e qual é a mensagem. Nós temos uma string comum. Eu posso publicar qualquer tipo de informação que eu quiser no RabbitMQ. A questão é que nós vamos ter que convertê-la para uma sequência de caracteres e fazer a publicação lá. Aqui embaixo tem esse comando de channel.assertqeue, passando a queue, o valor da fila, com await, porque isso aqui é assíncrono.

**[01:35]** Ao olhar o ReptMQ na parte de queues e streams, nós não temos nenhuma fila. Eu não posso publicar uma mensagem em uma fila que não existe. Ela não vai ser criada de forma automática. Então eu posso chegar aqui, colocar um xpto e adicionar essa fila com outras configurações se eu quiser também. Aí aqui na fila eu posso excluí-la a qualquer momento. Ou o próprio código pode mandar um comando para o ReptMQ fazer a criação. Então, esse Assert aqui, na verdade, ele tem alguns outros objetivos também, mas ele vai criar a fila se ela não existe. Isso aqui é uma questão de segurança, normalmente isso é feito no código. IconChannelSendToKill e passo o nome da fila e o valor do que vai ser publicado com esse tipo buffer, eu preciso converter para ele. Então se eu tiver um JSON, um objeto no JavaScript vou precisar fazer um JSONStringEyeFind ele vai precisar ter a versão dele em string. Aqui não é necessário a wait, depois mostra-se a mensagem de valor ali enviado, e aqui um setTimeout apenas para não fazer o fechamento na hora, isso aqui é apenas uma graça no meio do código.

**[02:56]** Então é feito aqui o connection close com um process.exit passando zero, isso aqui é apenas para poder terminar o processo com força ali no node. Na última aula nós vimos que é possível fazer o fechamento do canal. Quando eu faço o fechamento da conexão, todos os canais envolvidos com aquela conexão também são fechados. Então não é necessário fazer aquilo de forma explícita. Você vai fechar canais, mas em situações que você está abrindo vários canais, aí tem um canal que você usou para poder fazer alguma coisa, e aí ele é fechado. Então, ok, esse aqui é o nosso código. Ao rodá-lo, com o comando npx no Udimon apontando lá para o arquivo, ele vai mostrar que a mensagem foi enviada.

**[03:53]** Agora nós já temos aqui a resposta da interface com o nome da fila. Ao clicar nela temos várias informações. Na parte do Ready, que significa as mensagens prontas para ser lidas, eu tenho uma mensagem. Se eu rodar esse producer mais uma vez, ele vai publicar uma nova mensagem. Agora eu vou ter duas. A interface pode demorar alguns segundinhos. Nós, da ansiedade, vamos querer ficar atualizando toda hora para ver se a mensagem foi publicada de fato. Dentro da fila, com todas as informações disponíveis, nós conseguimos fazer o consumo aqui com GetMessages. Ao clicar aqui em GetMessages, é como se eu estivesse executando um consumidor ali na fila. Está aqui o payload, como nós falamos nas aulas de fundamento, com o Hello World, que são 12 bytes, e outras informações pertinentes também.

**[04:44]** que são 12 bytes, e outras informações pertinentes também. Algo que está no DNA do ReptMQ, quando um consumidor consome uma mensagem, ela é removida da fila, mas nesse caso, a interface está com o modo de ela ser reposicionada novamente, então ela não é removida. Vamos agora fazer a execução com um consumidor. Eu vou abrir uma nova aba do meu terminal e executar um comando parecido, porém aqui vai ser consumer.ts. E aí ele vai fazer o consumo das duas mensagens, ao olhar aqui E aí ele vai fazer o consumo das duas mensagens. Ao olhar aqui no WrappedMQ, não temos mais nada.

**[05:37]** Justamente mostrando esse comportamento que as mensagens são removidas. No código, como que se monta o consumidor? Ele é parecido com o produtor. Então, o topo é a mesma coisa. Você usa o MQP para poder criar a conexão, criar o canal. Face à seção da fila, justamente por questão, só para não certificar, se eu for consumir a fila, ela tem que existir. Aí tem esse console.log para poder só ficar um pouco melhor de entender o que está acontecendo, e está aqui o código de consumo, então se chama channel.consume, passando o nome da fila, e aqui vem a mensagem já para que nós possamos fazer a manipulação. Observe que dentro da mensagem tem-se outros dados como fields e properties, mas o conteúdo, o payload, está nesse content que está sendo convertido para string, porque vem um buffer aqui e o buffer nós não conseguiríamos fazer uma manipulação, então aqui ele está sendo convertido totalmente para string, na verdade dava até para fazer assim se a gente quisesse.

**[06:49]** Quando eu salvo o NodeMul vai recarregar os dois, então ele publica uma nova mensagem e eu consumi a nova mensagem ali com o valor reload, olha só. Às vezes pode ser que a mensagem não tenha nada, então esse if aqui muitas vezes é utilizado, porque se eu não tiver nada na mensagem, eu não vou fazer nada. Mas esse consume aqui, ele vai fazer algo diferente do producer, porque o producer morreu, apesar do Node.mon estar rodando, aqui o consumer não. Ele vai manter o processo do Node.js de pé ou da stack que você está utilizando de pé, aguardando novas mensagens. Então se eu publico uma mensagem daqui também, eu posso publicar aqui através do PublishMessage já vou ver que não vai ter nenhuma mensagem aqui porque tudo é muito rápido da forma que nós estamos testando agora veio a SDF para cá então ele fica rodando o tempo inteiro então o consumidor nada mais é do que um processo que vai recebendo as mensagens

---

← [Primeiro exemplo de conexão com RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a06-primeiro-exemplo-de-conexao-com-rabbitmq.md) · [Formato das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a01-formato-das-mensagens.md) →
