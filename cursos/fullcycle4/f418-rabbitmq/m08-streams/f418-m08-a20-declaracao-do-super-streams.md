---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 20
titulo: "Declaração do Super Streams"
duracao: "11:14"
status: transcrita
conteudo_id: 16354
video_id: "ed1a42da-b071-4b5f-a0f3-dea3f72f4d2b"
temas: []
---

# Declaração do Super Streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Super Streams - Teoria](../m08-streams/f418-m08-a19-super-streams-teoria.md) · [Publicando mensagens nos Super Streams](../m08-streams/f418-m08-a21-publicando-mensagens-nos-super-streams.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer a declaração de um super stream. Aqui nós vamos utilizar também os mesmos fundamentos já aprendidos com streams e as filas clássicas. Nós precisamos ter esse stream declarado e também quando produtores e consumidores vão iniciar o seu trabalho, eles podem fazer a acerção ou essa redeclaração só para ter a certeza que o SuperStream existe. Também se eles fizerem essa declaração com o SuperStream existindo e as informações divergirem, é o que a gente aprendeu lá atrás, o ReptMQ vai lançar um precondition failed da mesma forma. Mas não é possível no momento com a interface do ReptMQ Management criar um super stream. Nós podemos fazer isso através de comandos no terminal que o ReptMQ provê com a sua ferramenta, ou através das bibliotecas clientes, como a do Java, Node, qualquer uma delas vai permitir isso.

**[01:18]** Porque o Reptmq tem a sua API ali que permite fazer a criação desse super stream. Então vamos aqui para o terminal. Eu vou rodar esse comando, que é o exec no nó 1 do cluster que nós estamos rodando, apontando-lhe para o arquivo do Docker Compose correto, fazendo o bash. Então, aqui já dentro do container do ReptMQ, temos o comando do ReptMQ streams. Aí ele vai dar várias opções, esses dois aqui são voltados para o super stream. Eu posso adicionar um novo ou excluir o existente. Então, se você precisa adicionar listagens e colher dados. Então nós vamos fazer aqui o reptmq streams add super stream e nós precisamos passar o número de réplicas que é essa opção de partitions.

**[02:21]** Vamos colocar 3, porque ele vai criar automaticamente ali uma em cada nó. Na verdade ele vai criar em todos os nós. A gente precisa sempre lembrar que ele vai criar as três réplicas em todos os nós. Ele vai diluir isso de forma... Nós vamos ter todos os nós com as três réplicas. Eu vou dar o nome aqui do SuperStream de testeSuperStream. É bem rápido, ele já vai criar. Vamos olhar aqui no painel. Então nós podemos ver que na verdade, fisicamente, tem as três réplicas, elas são distintas, parece que elas são streams independentes, mas a questão é a lógica, é o conceito, o ReptMQ encara tudo isso aqui como um stream só, por isso que é chamado de super stream. Como eu não passei nada, a partir do número de partições ou réplicas, ele vai colocar um sufixo no final, que é o número incremental. Então, ele vai 0, 1, 2 e o número de partições ou réplicas que foram determinados.

**[03:35]** Então, cada réplica terá o seu líder, como já foi explicado. Vamos acessar aqui esse string 0. Então, tem o nó 1 como o líder e os outros como membros. Então tem o nó 1 como o líder e os outros como membros. Assim para os outros também. O 1 aqui é o nó 2 e o outro aqui é o nó 3. Temos também a exchange, que é criada automaticamente com o mesmo nome do superString, teste superString. Eu até era esse argumento, x superString igual a true, para o WebChimp que eu saber que é uma exchange, e até para, às vezes, não vamos colocar super alguma coisa, você vai colocar vendas, então é interessante ter isso aqui também a título de saber que não é para usar para outras coisas.

**[04:21]** E aqui está o roteamento padrão que ele cria para acontecer exatamente aquele cenário que nós vimos na aula anterior de saber para onde que a mensagem vai. Então, como eu não falei nada para ele, ele vai criar a routing key como sendo ali o número que vai bater com o sufixo do nome. Então se eu publicar a mensagem com a routing key 0, vai para a partição teste super string 0, senão vai para as outras. Esse xStringPartitionOrder é justamente uma forma de garantir esse roteando... ...que o delete super string.

**[05:27]** E é só retirar... ...o partition. Então, ele é excluído. Inclusive, não faça... Dá para excluir manualmente aqui, mas não é algo recomendado. Então, está totalmente limpo. Agora, eu vou adicionar o mesmo string novamente, mas em vez de passar o número de partições, nós vamos passar a opção binding keys. Aí eu vou colocar A, B e C. Pronto. Então agora nós vamos ver que o sufixo dos strings físicos é aquelas letrinhas que eu coloquei. Então aqui no roteamento eu tenho a routing key A, B e C que eu posso publicar a mensagem.

**[06:17]** Se eu colocar a routing key A vai para o teste super string A, se não vai para os outros correspondentes à sua letra. Mas mantém-se esses argumentos porque eu posso fazer algo de... eu não quero necessariamente colocar uma routing key dessa forma. Eu quero que ele faça uma distribuição usando um route robin para que nós tenhamos ali em determinado momento o mesmo número de mensagens. Eu posso pegar, criar um message ID por exemplo, uma mensagem, pode ser um UID, aí disso eu gero um hashing, que vai ser um número aleatório a partir do meu ID, que é a informação que eu quero usar e aí acontece aquilo que eu tinha falado anteriormente, de fazer a conta, de pegar esse número aleatório e fazer o resto da divisão pelo número de partições ou réplicas. Então, quando eu faço o resto da divisão por um número, eu só posso o número maior possível é esse número menos 1.

**[07:24]** Por exemplo, se eu faço aqui com 0, vai ser 0. Essa divisão por 1, essa divisão por 3 vai ser 1. Jogando 2 vai ser 2. Se eu jogar 3, vai ser 1. Então, aumentando aqui os números, ele vai ficar nessa repetição. Então, dado isso aqui, ele pode usar isso como referência para poder fazer esse roteamento. Então, ele mantém essas posições aqui que nós podemos usar se eu não quiser usar esse roteamento aqui, né? Eu quiser passar o A ou o B ou o C. Vamos ver agora como fazer essa declaração na aplicação.

**[08:13]** Eu vou pegar esse producer batch application aí eu vou chamá-lo de super producer batch application. Vou só colocar um super aqui, que vai ser o que a gente vai usar na aula e pra poder brincar. Nessa aula eu não quero publicar nada ainda, então vamos comentar até aqui embaixo. Vai só o env close aqui mesmo. Então a diferença é que eu pego o string creator, passo o nome do string, no caso do Java, e declaro que ele é um super stream e coloco aqui um creator. Coisas do Java. Tem gente que fica zoando às vezes pelo número de métodos, mas a gente já viu que isso aqui tudo são builders. Então, ele facilita bastante porque são muitas opções combinadas para que eu possa gerar produtores e qualquer outra coisa que seja. Então pronto, vamos fazer aqui a exclusão, eu vou excluir o string, e aí eu quero mudar o nome desse carinha aqui para superString.

**[09:28]** Então agora, vamos rodar o comando, ele só vai criar, então não tem que demonstrar nada, e nós vamos ver aqui o nosso string criado. demonstrar nada e nós vamos ver aqui o nosso string criado. Aí veja, por padrão ele criou com essas três partições, mas eu posso fazer aqui a especificação de quantas partições eu quero, 3, 5 ou o que você quiser. Se eu não estiver trabalhando com partição as binding keys que eu separo aqui cada uma é um parâmetro posso colocar quantas eu quiser aí vai criar o número de réplicas dado o número de elementos que se tem aqui tanto nessa seção nas bibliotecas quanto lá no terminal ou eu escolho partição ou escolho biden key não dá para colocar os dois ao mesmo tempo, é porque um, eu não estou interessado nas biden keys a pessoa vai criar ali as réplicas usando ali os números sequenciais, no outro eu quero criar o padrão.

**[10:46]** É importante entender isso. Da mesma forma aqui, se eu passar "-partitions", qualquer coisa, não importa. Ele vai mostrar aqui um erro. Não especifique os dois ao mesmo tempo, ou um ou outro. Então, aqui nós já declaramos o nosso string.

---

← [Super Streams - Teoria](../m08-streams/f418-m08-a19-super-streams-teoria.md) · [Publicando mensagens nos Super Streams](../m08-streams/f418-m08-a21-publicando-mensagens-nos-super-streams.md) →
